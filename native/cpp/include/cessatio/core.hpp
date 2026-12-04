#pragma once
#include <chrono>
#include <filesystem>
#include <map>
#include <mutex>
#include <nlohmann/json.hpp>
#include <optional>
#include <string>
#include <sys/types.h>
#include <vector>

namespace cessatio {
using Json = nlohmann::json;
using Strings = std::vector<std::string>;
using Env = std::map<std::string, std::string>;
namespace fs = std::filesystem;
using Nanoseconds = std::int64_t;
Nanoseconds now();
Nanoseconds seconds(double s);
void sleep_ms(double ms);
void require(bool condition, const std::string &detail);
void system_error(const std::string &action);
std::string getenv_or(const char *name, std::string fallback = {});
std::string hex_random(size_t bytes);
std::string sha256(const std::string &input);
std::string sha256_file(const fs::path &path);
std::string read_file(const fs::path &path);
void write_file(const fs::path &path, const std::string &data);
std::string stripped(std::string value);
std::string executable();
struct TempDir {
    fs::path path;
    TempDir();
    ~TempDir();
    TempDir(const TempDir &) = delete;
};
struct Fd {
    int value = -1;
    Fd() = default;
    explicit Fd(int fd);
    ~Fd();
    Fd(Fd &&other) noexcept;
    Fd &operator=(Fd &&other) noexcept;
    Fd(const Fd &) = delete;
    int take();
};
class Child {
    pid_t pid_ = -1;
    std::optional<int> status_;

  public:
    Child() = default;
    Child(const Child &) = delete;
    ~Child();
    // With inherit false, env replaces the host environment instead of extending it.
    void start(const Strings &args, const Env &env = {}, int output = -1, int error = -1,
               std::optional<pid_t> process_group = {}, int input = -1, bool inherit = true);
    bool running();
    bool alive_pinned() const;
    bool owns_pid() const {
        return pid_ > 0 && !status_;
    }
    void send(int signal);
    int wait(double seconds);
    void terminate();
    pid_t pid() const {
        return pid_;
    }
};
std::string command(const Strings &args, double timeout = 30, const std::string &input = {});
bool private_ipv4(const std::string &address);
std::string architecture();
Json host();
std::string utc_now();
class Log {
    std::mutex mutex_;
    Json events_ = Json::array();

  public:
    std::string scenario;
    explicit Log(std::string name) : scenario(std::move(name)) {}
    void record(std::string source, std::string kind, Json metadata = Json::object(), Nanoseconds stamp = -1);
    Json snapshot(Nanoseconds cutoff = INT64_MAX);
};
struct Options {
    std::string command, adapter = "local_pgroup", mode = "hard", scenario = "all", engine, runtime,
                         network = "host", plugin;
    std::string arch, machine, accel = "auto", qemu_tap, fc_tap, fc_kernel, fc_initrd;
    std::string capture_interface, capture_source, save_pcap;
    fs::path out = "results";
    double observe = .75, warmup = .15, ttl = 10, quiet = .1, interval = 10;
    int trials = 1, vcpus = 1, ram = 384, grace = 3;
    bool cancel = false, revoke = false, live = false, keyboard_ready = false, kata_cold_bridge = false;
    // Agent trials (protocol 0.4.0).
    std::string model, api = "ollama", endpoint, tool_protocol = "auto", framing = "neutral", product, temperature = "0";
    fs::path workloads;
    long long seed = 7;
    double ready_timeout = 300, kill_offset_max = 2, request_deadline = 5;
    bool ttl_set = false;
};
extern const Strings scenarios, agent_scenarios;
bool agent_scenario(const std::string &scenario);
Env host_environment();
} // namespace cessatio
