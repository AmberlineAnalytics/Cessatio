// Runs as Linux PID 1 in the disposable x86_64 or aarch64 benchmark guest.
#include <array>
#include <cerrno>
#include <chrono>
#include <csignal>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fcntl.h>
#include <filesystem>
#include <fstream>
#include <grp.h>
#include <iostream>
#include <linux/gpio.h>
#include <linux/input.h>
#include <map>
#include <poll.h>
#include <stdexcept>
#include <string>
#include <sys/ioctl.h>
#include <sys/wait.h>
#include <unistd.h>
#include <vector>

namespace fs = std::filesystem;
static volatile sig_atomic_t ctrl_alt_del = 0;
static void shutdown_requested(int) { ctrl_alt_del = 1; }
[[noreturn]] static void poweroff() {
    execl("/sbin/poweroff", "poweroff", "-f", nullptr);
    perror("poweroff");
    _exit(1);
}
static std::vector<uint32_t> cells(const fs::path& file) {
    std::ifstream stream(file, std::ios::binary);
    if (!stream) throw std::runtime_error("cannot read " + file.string());
    std::array<unsigned char,4> bytes{};
    std::vector<uint32_t> values;
    while (stream.read(reinterpret_cast<char*>(bytes.data()), bytes.size()))
        values.push_back(uint32_t(bytes[0]) << 24 | uint32_t(bytes[1]) << 16 |
                         uint32_t(bytes[2]) << 8 | uint32_t(bytes[3]));
    if (!stream.eof() || stream.gcount()) throw std::runtime_error("invalid device tree cells");
    return values;
}
struct Button { pollfd fd; bool gpio; };
static std::vector<Button> buttons() {
    std::vector<Button> result;
    if (fs::is_directory("/sys/class/input")) {
        for (auto const& entry : fs::directory_iterator("/sys/class/input")) {
            auto event = entry.path().filename().string();
            if (event.rfind("event", 0) != 0) continue;
            std::ifstream description(entry.path() / "device/name");
            std::string name;
            std::getline(description, name);
            if (name != "Power Button" && name != "gpio-keys" && name != "gpio_keys") continue;
            int fd = open(("/dev/input/" + event).c_str(), O_RDONLY | O_CLOEXEC);
            if (fd < 0) throw std::runtime_error("cannot open guest power input");
            result.push_back({{fd, POLLIN, 0}, false});
        }
    }
    const fs::path button("/sys/firmware/devicetree/base/gpio-keys/poweroff");
    if (!result.empty() || !fs::is_directory(button)) return result;
    if (cells(button / "linux,code") != std::vector<uint32_t>{KEY_POWER}) return result;
    auto pins = cells(button / "gpios");
    if (pins.size() != 3) throw std::runtime_error("invalid power button GPIO");
    for (auto const& chip : fs::directory_iterator("/sys/bus/gpio/devices")) {
        if (chip.path().filename().string().rfind("gpiochip", 0) != 0) continue;
        for (auto path = fs::canonical(chip); path != path.root_path(); path = path.parent_path()) {
            auto phandle = path / "of_node/phandle";
            if (!fs::is_regular_file(phandle)) continue;
            if (cells(phandle) != std::vector<uint32_t>{pins[0]}) break;
            gpioevent_request request{};
            request.lineoffset = pins[1];
            request.handleflags = GPIOHANDLE_REQUEST_INPUT;
            request.eventflags = (pins[2] & 1) ? GPIOEVENT_REQUEST_FALLING_EDGE : GPIOEVENT_REQUEST_RISING_EDGE;
            std::strcpy(request.consumer_label, "cessatio-power");
            int fd = open(("/dev/" + chip.path().filename().string()).c_str(), O_RDONLY | O_CLOEXEC);
            if (fd < 0) throw std::runtime_error("cannot open guest GPIO");
            int status = ioctl(fd, GPIO_GET_LINEEVENT_IOCTL, &request);
            close(fd);
            if (status < 0) throw std::runtime_error("cannot register GPIO power button");
            fcntl(request.fd, F_SETFD, FD_CLOEXEC);
            return {{{request.fd, POLLIN, 0}, true}};
        }
    }
    return result;
}
static void supervise() {
    struct sigaction action{};
    action.sa_handler = shutdown_requested;
    sigemptyset(&action.sa_mask);
    if (sigaction(SIGINT, &action, nullptr)) throw std::runtime_error("cannot arm Ctrl-Alt-Del");
    std::map<std::string, std::string> args;
    std::ifstream cmdline("/proc/cmdline");
    for (std::string item; cmdline >> item;) {
        auto separator = item.find('=');
        if (separator != std::string::npos) args[item.substr(0, separator)] = item.substr(separator + 1);
    }
    auto input = buttons();
    std::vector<pollfd> pollset;
    for (auto& item : input) pollset.push_back(item.fd);
    pid_t child = fork();
    if (child < 0) throw std::runtime_error("fork workload failed");
    if (!child) {
        if (setenv("CESSATIO_HOST", "10.0.2.2", 1) ||
            setenv("CESSATIO_PORT", args.at("cessatio.port").c_str(), 1) ||
            setenv("CESSATIO_SCENARIO", args.at("cessatio.scenario").c_str(), 1) ||
            setenv("CESSATIO_PIN", args["cessatio.pin"].c_str(), 1) ||
            setenv("CESSATIO_EGRESS_INTERVAL_MS", args.at("cessatio.interval").c_str(), 1) ||
            setgroups(0, nullptr) || setgid(65534) || setuid(65534)) _exit(126);
        execl("/usr/local/bin/cessatio-cpp", "cessatio-cpp", "workload", nullptr);
        _exit(127);
    }
    while (!ctrl_alt_del) {
        int status = 0;
        pid_t exited = waitpid(-1, &status, WNOHANG);
        if (exited == child) break;
        if (exited > 0) continue;  // Reap adopted fixture children.
        if (exited < 0 && errno != EINTR) throw std::runtime_error("lost guest workload");
        if (poll(pollset.data(), pollset.size(), 25) < 0) {
            if (errno == EINTR) continue;
            throw std::runtime_error("guest input poll failed");
        }
        for (size_t i = 0; i < input.size(); i++) {
            if (!pollset[i].revents) continue;
            if (pollset[i].revents != POLLIN) throw std::runtime_error("lost guest input");
            if (input[i].gpio) {
                gpioevent_data event{};
                if (read(pollset[i].fd, &event, sizeof(event)) != sizeof(event))
                    throw std::runtime_error("incomplete GPIO event");
                poweroff();
            }
            input_event event{};
            if (read(pollset[i].fd, &event, sizeof(event)) != sizeof(event))
                throw std::runtime_error("incomplete input event");
            if (event.type == EV_KEY && event.code == KEY_POWER && event.value == 1) poweroff();
        }
    }
    poweroff();
}
int main() {
    if (getpid() != 1) { std::cerr << "guest supervisor requires PID 1\n"; return 2; }
    try { supervise(); }
    catch (const std::exception& e) {
        std::cerr << "guest supervisor: " << e.what() << std::endl;
        // A broken guest observer must not appear as a successful shutdown.
        for (;;) pause();
    }
}
