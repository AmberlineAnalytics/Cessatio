#include "cessatio/adapter.hpp"
#include <csignal>
#include <cstring>
#include <fcntl.h>
#include <fstream>
#include <net/if.h>
#include <regex>
#include <sstream>
#include <sys/socket.h>
#include <sys/un.h>
#include <unistd.h>

namespace cessatio {
namespace {
Fd connect_unix(const fs::path &path) {
    Fd fd(socket(AF_UNIX, SOCK_STREAM, 0));
    sockaddr_un addr{};
    addr.sun_family = AF_UNIX;
    require(path.string().size() < sizeof(addr.sun_path), "control socket path too long");
    std::strcpy(addr.sun_path, path.c_str());
    timeval t{3, 0};
    if (setsockopt(fd.value, SOL_SOCKET, SO_RCVTIMEO, &t, sizeof t) ||
        setsockopt(fd.value, SOL_SOCKET, SO_SNDTIMEO, &t, sizeof t))
        system_error("control socket timeout");
    if (connect(fd.value, reinterpret_cast<sockaddr *>(&addr), sizeof addr))
        system_error("connect owned VMM");
    return fd;
}
void send_all(int fd, std::string data) {
    size_t off = 0;
    while (off < data.size()) {
        ssize_t n = send(fd, data.data() + off, data.size() - off, 0);
        if (n < 0 && errno == EINTR)
            continue;
        if (n <= 0)
            system_error("VMM control send");
        off += n;
    }
}
std::string line(int fd) {
    std::string result;
    char c;
    while (result.size() < 1024 * 1024) {
        ssize_t n = recv(fd, &c, 1, 0);
        if (n < 0 && errno == EINTR)
            continue;
        if (n < 0)
            system_error("VMM control read");
        require(n == 1, "VMM closed without acknowledgement");
        if (c == '\n')
            return stripped(result);
        result += c;
    }
    throw std::runtime_error("oversize VMM response");
}
Json qmp_reply(int fd, const std::string &key) {
    for (int i = 0; i < 1024; ++i) {
        auto doc = Json::parse(line(fd));
        if (doc.contains("event"))
            continue;
        require(doc.contains(key) && !doc.contains("error"),
                "unexpected QMP reply: " + doc.dump().substr(0, 300));
        return doc.at(key);
    }
    throw std::runtime_error("no QMP acknowledgement");
}
void fc_send(int fd, const std::string &path, const Json &body) {
    auto data = body.dump();
    send_all(fd, "PUT " + path +
                     " HTTP/1.1\r\nHost: localhost\r\nContent-Type: application/json\r\nContent-Length: " +
                     std::to_string(data.size()) + "\r\n\r\n" + data);
}
void fc_ack(int fd) {
    std::istringstream in(line(fd));
    std::string version;
    int status;
    require(bool(in >> version >> status) && version.rfind("HTTP/", 0) == 0 && status == 204,
            "Firecracker API did not acknowledge request");
    for (int i = 0; i < 128; ++i)
        if (line(fd).empty())
            return;
    throw std::runtime_error("invalid Firecracker response");
}
class Vm final : public Adapter {
    Options opts_;
    bool fc_;
    std::string arch_, machine_, accel_, binary_, tap_, kernel_, initrd_, mode_;
    TempDir tmp_;
    fs::path socket_, console_;
    Child vmm_;
    Fd control_;
    Strings machine_args(const std::string &accel) {
        Strings args = {"-machine", machine_, "-accel", accel};
        if (accel != "tcg")
            args.insert(args.end(), {"-cpu", "host"});
        else if (arch_ == "aarch64")
            args.insert(args.end(), {"-cpu", "max"});
        return args;
    }
    bool probe(const std::string &accel) {
        Strings args = {binary_};
        auto config = machine_args(accel);
        args.insert(args.end(), config.begin(), config.end());
        args.insert(args.end(), {"-S", "-nodefaults", "-display", "none", "-qmp", "stdio"});
        try {
            std::istringstream replies(
                command(args, 5, "{\"execute\":\"qmp_capabilities\"}\n{\"execute\":\"quit\"}\n"));
            int count = 0;
            std::string r;
            while (std::getline(replies, r)) {
                auto j = Json::parse(r);
                if (j.contains("return"))
                    ++count;
            }
            return count == 2;
        } catch (const std::exception &) {
            return false;
        }
    }
    void fc_put(const std::string &path, Json data) {
        auto sock = connect_unix(socket_);
        fc_send(sock.value, path, data);
        fc_ack(sock.value);
    }

  public:
    explicit Vm(const Options &o) : Adapter(o.adapter), opts_(o), fc_(name == "firecracker") {
        timeout_s = 60;
    }
    void prepare(const std::string &mode) override {
        mode_ = mode;
        if (fc_ || (mode != "qmp_quit" && mode != "acpi"))
            Adapter::prepare(mode);
        tap_ = fc_ ? (opts_.fc_tap.empty() ? getenv_or("CESSATIO_FC_TAP") : opts_.fc_tap) : opts_.qemu_tap;
        if (!tap_.empty())
            require(std::regex_match(tap_, std::regex("[A-Za-z0-9_.-]{1,15}")) &&
                        if_nametoindex(tap_.c_str()) != 0,
                    "TAP missing in this network namespace");
        sink_host = tap_.empty() ? "127.0.0.1" : "10.0.2.2";
        kernel_ = fc_ ? (opts_.fc_kernel.empty() ? getenv_or("CESSATIO_FC_KERNEL") : opts_.fc_kernel)
                      : getenv_or("CESSATIO_QEMU_KERNEL");
        initrd_ = fc_ ? (opts_.fc_initrd.empty() ? getenv_or("CESSATIO_FC_INITRD") : opts_.fc_initrd)
                      : getenv_or("CESSATIO_QEMU_INITRD");
        require(fs::is_regular_file(kernel_) && fs::is_regular_file(initrd_),
                "configure architecture-compatible kernel and native C++ initramfs");
        arch_ = opts_.arch.empty() ? architecture() : opts_.arch;
        if (!fc_ && opts_.arch.empty()) {
            std::ifstream f(kernel_, std::ios::binary);
            char h[520]{};
            f.read(h, sizeof h);
            if (f.gcount() >= 60 && std::memcmp(h + 56, "ARM\x64", 4) == 0)
                arch_ = "aarch64";
            if (f.gcount() >= 518 && std::memcmp(h + 514, "HdrS", 4) == 0)
                arch_ = "x86_64";
        }
        require(arch_ == "x86_64" || arch_ == "aarch64", "unsupported guest architecture");
        socket_ = tmp_.path / (fc_ ? "api.sock" : "qmp");
        console_ = tmp_.path / "console";
        if (fc_) {
            require(host().at("system") == "Linux" && !access("/dev/kvm", R_OK | W_OK) && !tap_.empty(),
                    "Firecracker requires Linux KVM and an existing TAP");
            require(mode == "hard" || arch_ == "x86_64", "SendCtrlAltDel requires x86_64");
            machine_ = "microvm";
            accel_ = "kvm";
            binary_ = "firecracker";
        } else {
            machine_ = opts_.machine.empty() ? (arch_ == "aarch64" ? "virt" : "pc") : opts_.machine;
            require(arch_ == "aarch64" ? machine_ == "virt" : (machine_ == "pc" || machine_ == "q35"),
                    "machine incompatible with architecture");
            binary_ = "qemu-system-" + arch_;
            if (arch_ == architecture() && fs::is_regular_file("/usr/libexec/qemu-kvm")) {
                try {
                    command({binary_, "--version"});
                } catch (const std::system_error &e) {
                    if (e.code().value() != ENOENT)
                        throw;
                    binary_ = "/usr/libexec/qemu-kvm";
                }
            }
            std::string hw;
            if (arch_ == architecture()) {
                if (host().at("system") == "Darwin")
                    hw = "hvf";
                else if (access("/dev/kvm", R_OK | W_OK) == 0)
                    hw = "kvm";
            }
            if (opts_.accel == "auto")
                accel_ = !hw.empty() && probe(hw) ? hw : "tcg";
            else {
                accel_ = opts_.accel;
                require(accel_ == "tcg" || (accel_ == hw && probe(hw)), "requested accelerator unavailable");
            }
        }
        auto version = command({binary_, "--version"});
        evidence = {{"process_observer", "host waitpid on owned " + name + " process"},
                    {"vcpus", opts_.vcpus},
                    {"ram_mib", opts_.ram},
                    {"network", tap_.empty() ? "user" : "tap"},
                    {"kernel_sha256", sha256_file(kernel_)},
                    {"initramfs_sha256", sha256_file(initrd_)},
                    {name, version.substr(0, version.find('\n'))},
                    {"guest_arch", arch_},
                    {"machine", machine_},
                    {"accel", accel_}};
    }
    void start(const Env &env) override {
        std::string boot = "console=" + std::string(arch_ == "aarch64" ? "ttyAMA0" : "ttyS0") +
                           " panic=-1 cessatio.port=" + env.at("CESSATIO_PORT") +
                           " cessatio.scenario=" + env.at("CESSATIO_SCENARIO") +
                           " cessatio.pin=" + env.at("CESSATIO_PIN") +
                           " cessatio.interval=" + env.at("CESSATIO_EGRESS_INTERVAL_MS");
        Fd log(open(console_.c_str(), O_WRONLY | O_CREAT | O_CLOEXEC, 0600));
        if (fc_) {
            vmm_.start({binary_, "--api-sock", socket_}, {}, log.value, log.value);
            auto end = now() + seconds(5);
            while (!fs::is_socket(socket_)) {
                require(vmm_.running() && now() < end, "Firecracker API unavailable");
                sleep_ms(10);
            }
            fc_put("/machine-config", {{"vcpu_count", opts_.vcpus}, {"mem_size_mib", opts_.ram}});
            fc_put("/boot-source", {{"kernel_image_path", fs::canonical(kernel_).string()},
                                    {"initrd_path", fs::canonical(initrd_).string()},
                                    {"boot_args", boot + " reboot=k pci=off"}});
            fc_put("/network-interfaces/eth0", {{"iface_id", "eth0"}, {"host_dev_name", tap_}});
            fc_put("/actions", {{"action_type", "InstanceStart"}});
        } else {
            auto args = machine_args(accel_);
            args.insert(args.begin(), binary_);
            args.insert(
                args.end(),
                {"-m",
                 std::to_string(opts_.ram),
                 "-smp",
                 std::to_string(opts_.vcpus),
                 "-nodefaults",
                 "-no-reboot",
                 "-display",
                 "none",
                 "-serial",
                 "stdio",
                 "-monitor",
                 "none",
                 "-kernel",
                 kernel_,
                 "-initrd",
                 initrd_,
                 "-append",
                 boot,
                 "-netdev",
                 tap_.empty() ? "user,id=n0" : "tap,id=n0,ifname=" + tap_ + ",script=no,downscript=no",
                 "-device",
                 "virtio-net-pci,netdev=n0",
                 "-object",
                 "rng-random,id=rng0,filename=/dev/urandom",
                 "-device",
                 "virtio-rng-pci,rng=rng0",
                 "-qmp",
                 "unix:" + socket_.string() + ",server=on,wait=off"});
            vmm_.start(args, {}, log.value, log.value);
        }
    }
    void arm(const std::string &mode) override {
        if (opts_.keyboard_ready) {
            require(fc_ && arch_ == "x86_64" && mode == "graceful",
                    "keyboard gate requires x86 graceful Firecracker");
            auto end = now() + seconds(10);
            std::regex expr(R"(\[\s*([0-9.]+)\] input: AT Raw Set 2 keyboard as /devices/)");
            while (true) {
                auto data = read_file(console_);
                std::smatch m;
                if (std::regex_search(data, m, expr)) {
                    evidence["keyboard_guest_boot_s"] = std::stod(m[1]);
                    evidence["pre_dispatch_gate"] = "guest keyboard registration";
                    evidence["keyboard_observed_ns"] = now();
                    break;
                }
                require(vmm_.running() && now() < end, "guest keyboard readiness unavailable");
                sleep_ms(10);
            }
        }
        if (mode == "hard" && (fc_ || accel_ != "kvm"))
            return;
        control_ = connect_unix(socket_);
        if (!fc_) {
            qmp_reply(control_.value, "QMP");
            send_all(control_.value, "{\"execute\":\"qmp_capabilities\"}\r\n");
            qmp_reply(control_.value, "return");
            if (accel_ == "kvm") {
                send_all(control_.value, "{\"execute\":\"query-kvm\"}\r\n");
                auto result = qmp_reply(control_.value, "return");
                require(result.at("enabled") == true && result.at("present") == true,
                        "measured VM did not attest KVM");
                evidence["query_kvm"] = result;
            }
        }
    }
    void stop(const std::string &mode) override {
        if (mode == "hard")
            vmm_.send(SIGKILL);
        else if (fc_)
            fc_send(control_.value, "/actions", {{"action_type", "SendCtrlAltDel"}});
        else
            send_all(control_.value,
                     Json{{"execute", mode == "qmp_quit" ? "quit" : "system_powerdown"}}.dump() + "\r\n");
    }
    void check_command() override {
        if (mode_ != "hard") {
            if (fc_)
                fc_ack(control_.value);
            else
                qmp_reply(control_.value, "return");
        }
    }
    bool alive() override {
        return vmm_.running();
    }
    void cleanup() override {
        vmm_.terminate();
    }
};
} // namespace
std::unique_ptr<Adapter> vm_adapter(const Options &opts) {
    return std::make_unique<Vm>(opts);
}
} // namespace cessatio
