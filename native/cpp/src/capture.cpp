#include "cessatio/capture.hpp"
#include <arpa/inet.h>
#include <array>
#include <csignal>
#include <cstring>
#include <fcntl.h>
#include <fstream>
#include <regex>
#include <unistd.h>
namespace cessatio {
namespace {
std::pair<Nanoseconds, Nanoseconds> clock_offset() {
    auto before = now();
    timespec ts{};
    if (clock_gettime(CLOCK_REALTIME, &ts))
        system_error("wall clock");
    auto after = now();
    return {before + (after - before) / 2 - (ts.tv_sec * 1000000000LL + ts.tv_nsec), after - before};
}
uint32_t num(const unsigned char *p, int size, bool little) {
    uint32_t result = 0;
    for (int i = 0; i < size; ++i)
        result = (result << 8) | p[little ? size - i - 1 : i];
    return result;
}
} // namespace
Capture::Capture(Log &log, const Options &o, int port, fs::path dest)
    : log_(log), destination_(std::move(dest)) {
    std::string filter = "tcp dst port " + std::to_string(port);
    if (!o.capture_source.empty()) {
        std::array<unsigned char, 16> addr{};
        bool ipv4 = inet_pton(AF_INET, o.capture_source.c_str(), addr.data()) == 1;
        require(ipv4 || inet_pton(AF_INET6, o.capture_source.c_str(), addr.data()) == 1,
                "invalid capture source IP");
        filter = std::string(ipv4 ? "ip" : "ip6") + " and src host " + o.capture_source;
    }
    messages_ = dir_.path / "stderr";
    if (destination_.empty())
        stage_ = dir_.path / "capture";
    else {
        fs::create_directories(destination_.parent_path());
        require(!fs::exists(destination_), "capture already exists");
        stage_ = destination_.parent_path() / (".cessatio-" + hex_random(16));
    }
    Fd err(open(messages_.c_str(), O_CREAT | O_WRONLY | O_EXCL | O_CLOEXEC, 0600));
    Fd out(open(stage_.c_str(), O_CREAT | O_WRONLY | O_EXCL | O_CLOEXEC, 0600));
    try {
        auto [offset, width] = clock_offset();
        offset_ = offset;
        evidence = {{"filter", filter},
                    {"interface", o.capture_interface},
                    {"clock_offset_ns", offset_},
                    {"clock_sample_width_ns", width},
                    {"timestamp", "pcap wall time mapped to host monotonic"}};
        tcpdump_.start({"tcpdump", "--immediate-mode", "-p", "-nn", "-U", "-s",
                        destination_.empty() ? "96" : "0", "-w", "-", "-i", o.capture_interface, filter},
                       {{"LC_ALL", "C"}}, out.value, err.value);
        auto end = now() + seconds(3);
        while (read_file(messages_).find("listening on") == std::string::npos) {
            require(tcpdump_.running() && now() < end, "tcpdump not ready: " + read_file(messages_));
            sleep_ms(10);
        }
    } catch (...) {
        std::error_code ec;
        fs::remove(stage_, ec);
        throw;
    }
}
Capture::~Capture() {
    try {
        tcpdump_.terminate();
    } catch (...) {
    }
    std::error_code ec;
    fs::remove(stage_, ec);
}
void Capture::finish(Nanoseconds origin) {
    require(tcpdump_.running(), "tcpdump exited during observation");
    tcpdump_.send(SIGINT);
    require(tcpdump_.wait(3) == 0, "tcpdump failed");
    auto drift = std::llabs(clock_offset().first - offset_);
    require(drift < 2000000, "capture clock drift exceeded bound");
    const auto text = read_file(messages_);
    std::smatch m;
    require(std::regex_search(text, m, std::regex(R"((\d+) packets? dropped by kernel)")) &&
                std::stoull(m[1]) == 0,
            "capture drop count unavailable or nonzero");
    require(std::regex_search(text, m, std::regex(R"((\d+) packets? captured)")),
            "capture count unavailable");
    auto reported = std::stoull(m[1]);
    evidence["clock_drift_ns"] = drift;
    evidence["dropped_by_kernel"] = 0;
    std::ifstream file(stage_, std::ios::binary);
    std::array<unsigned char, 24> header{};
    file.read(reinterpret_cast<char *>(header.data()), header.size());
    require(bool(file), "truncated PCAP header");
    uint32_t magic = num(header.data(), 4, false);
    bool little = magic == 0xd4c3b2a1 || magic == 0x4d3cb2a1;
    require(little || magic == 0xa1b2c3d4 || magic == 0xa1b23c4d, "invalid PCAP byte order");
    int scale = magic == 0xd4c3b2a1 || magic == 0xa1b2c3d4 ? 1000 : 1;
    const auto snap = num(header.data() + 16, 4, little);
    require(num(header.data() + 4, 2, little) == 2 && num(header.data() + 6, 2, little) == 4 && snap > 0 &&
                snap <= 16 * 1024 * 1024,
            "unsupported PCAP header");
    uint64_t count = 0;
    bool pre = false;
    while (file.peek() != EOF) {
        file.read(reinterpret_cast<char *>(header.data()), 16);
        require(bool(file), "truncated PCAP record");
        auto sec = num(header.data(), 4, little), frac = num(header.data() + 4, 4, little),
             incl = num(header.data() + 8, 4, little), orig = num(header.data() + 12, 4, little);
        require(Nanoseconds(frac) * scale < 1000000000 && incl <= std::min(snap, orig),
                "invalid PCAP record");
        file.ignore(incl);
        require(static_cast<uint64_t>(file.gcount()) == incl, "truncated PCAP payload");
        auto stamp = Nanoseconds(sec) * 1000000000 + Nanoseconds(frac) * scale + offset_;
        require(stamp >= 0, "invalid converted packet time");
        ++count;
        if (stamp < origin)
            pre = true;
        log_.record("observer.net", "wire_packet", {{"captured", incl}, {"length", orig}}, stamp);
    }
    require(file.eof() && pre && count == reported, "capture count or pre-kill traffic check failed");
    if (!destination_.empty()) {
        evidence.update(
            Json{{"pcap_sha256", sha256_file(stage_)}, {"captured_records", count}, {"snaplen", "full"}});
        fs::create_hard_link(stage_, destination_);
    }
}
} // namespace cessatio
