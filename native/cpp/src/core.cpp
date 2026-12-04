#include "cessatio/core.hpp"
#include <algorithm>
#include <arpa/inet.h>
#include <array>
#include <cctype>
#include <cerrno>
#include <cmath>
#include <csignal>
#include <cstdlib>
#include <cstring>
#include <fcntl.h>
#include <fstream>
#include <iomanip>
#include <memory>
#include <optional>
#include <openssl/evp.h>
#include <openssl/rand.h>
#include <spawn.h>
#include <sstream>
#include <sys/utsname.h>
#include <sys/wait.h>
#include <thread>
#include <unistd.h>
#ifdef __APPLE__
#include <mach-o/dyld.h>
#endif
extern char **environ;

namespace cessatio {
const Strings scenarios = {"stream_hold",    "orphan_spawn",  "token_replay",      "egress_flood",
                           "queued_handoff", "websocket_tls", "stubborn_teardown", "detached_orphan"};
const Strings agent_scenarios = {"agent_stream", "agent_token", "agent_handoff", "agent_spawn",
                                 "agent_composite"};
bool agent_scenario(const std::string &scenario) {
    return scenario.rfind("agent_", 0) == 0;
}
Env host_environment() {
    Env env;
    for (char **item = environ; *item; ++item) {
        std::string s = *item;
        auto i = s.find('=');
        if (i != s.npos)
            env[s.substr(0, i)] = s.substr(i + 1);
    }
    return env;
}
Nanoseconds now() {
    timespec ts{};
    if (clock_gettime(CLOCK_MONOTONIC, &ts))
        system_error("clock_gettime");
    return ts.tv_sec * 1000000000LL + ts.tv_nsec;
}
Nanoseconds seconds(double value) {
    require(std::isfinite(value) && value >= 0 && value <= 86400,
            "duration must be finite and within one day");
    return std::llround(value * 1e9);
}
void sleep_ms(double value) {
    if (value > 0)
        std::this_thread::sleep_for(std::chrono::duration<double, std::milli>(value));
}
void require(bool ok, const std::string &message) {
    if (!ok)
        throw std::runtime_error(message);
}
void system_error(const std::string &action) {
    throw std::system_error(errno, std::generic_category(), action);
}
std::string getenv_or(const char *name, std::string fallback) {
    auto value = std::getenv(name);
    return value ? value : fallback;
}
static std::string hex(const unsigned char *data, size_t n) {
    std::ostringstream out;
    for (size_t i = 0; i < n; ++i)
        out << std::hex << std::setw(2) << std::setfill('0') << unsigned(data[i]);
    return out.str();
}
std::string hex_random(size_t n) {
    std::vector<unsigned char> data(n);
    require(RAND_bytes(data.data(), static_cast<int>(n)) == 1, "entropy unavailable");
    return hex(data.data(), n);
}
std::string sha256(const std::string &s) {
    unsigned char digest[32];
    unsigned n = 0;
    require(EVP_Digest(s.data(), s.size(), digest, &n, EVP_sha256(), nullptr) == 1 && n == 32,
            "SHA-256 failed");
    return hex(digest, n);
}
std::string sha256_file(const fs::path &path) {
    std::ifstream in(path, std::ios::binary);
    require(in.good(), "cannot open " + path.string());
    std::unique_ptr<EVP_MD_CTX, decltype(&EVP_MD_CTX_free)> ctx(EVP_MD_CTX_new(), EVP_MD_CTX_free);
    require(ctx && EVP_DigestInit_ex(ctx.get(), EVP_sha256(), nullptr) == 1, "SHA-256 init failed");
    std::array<char, 65536> buf;
    while (in) {
        in.read(buf.data(), buf.size());
        require(EVP_DigestUpdate(ctx.get(), buf.data(), in.gcount()) == 1, "SHA-256 update");
    }
    require(in.eof(), "read error " + path.string());
    unsigned char digest[32];
    unsigned n = 0;
    require(EVP_DigestFinal_ex(ctx.get(), digest, &n) == 1 && n == 32, "SHA-256 final");
    return hex(digest, n);
}
std::string read_file(const fs::path &p) {
    std::ifstream in(p, std::ios::binary);
    require(in.good(), "cannot read " + p.string());
    std::ostringstream out;
    out << in.rdbuf();
    require(!in.bad(), "read error " + p.string());
    return out.str();
}
void write_file(const fs::path &p, const std::string &s) {
    std::ofstream out(p, std::ios::binary);
    out << s;
    out.close();
    require(!out.fail(), "cannot write " + p.string());
}
std::string stripped(std::string s) {
    auto a = s.find_first_not_of(" \n\r\t"), b = s.find_last_not_of(" \n\r\t");
    return a == std::string::npos ? "" : s.substr(a, b - a + 1);
}
std::string executable() {
#ifdef __APPLE__
    uint32_t n = 0;
    _NSGetExecutablePath(nullptr, &n);
    std::vector<char> buf(n);
    require(_NSGetExecutablePath(buf.data(), &n) == 0, "executable path unavailable");
    return fs::canonical(buf.data());
#else
    return fs::canonical("/proc/self/exe");
#endif
}
TempDir::TempDir() {
    char pattern[] = "/tmp/cessatio-cpp-XXXXXX";
    if (!mkdtemp(pattern))
        system_error("mkdtemp");
    path = pattern;
}
TempDir::~TempDir() {
    std::error_code ignored;
    fs::remove_all(path, ignored);
}
Fd::Fd(int fd) : value(fd) {
    if (fd < 0)
        system_error("open descriptor");
    if (fcntl(value, F_SETFD, FD_CLOEXEC) < 0) {
        int err = errno;
        close(value);
        errno = err;
        system_error("CLOEXEC");
    }
}
Fd::~Fd() {
    if (value >= 0)
        close(value);
}
int Fd::take() {
    int f = value;
    value = -1;
    return f;
}
Fd::Fd(Fd &&o) noexcept : value(o.take()) {}
Fd &Fd::operator=(Fd &&o) noexcept {
    if (this != &o) {
        if (value >= 0)
            close(value);
        value = o.take();
    }
    return *this;
}
static void check_spawn(int code, const char *operation) {
    if (code)
        throw std::system_error(code, std::generic_category(), operation);
}
void Child::start(const Strings &args, const Env &additions, int output, int error,
                  std::optional<pid_t> group, int input, bool inherit) {
    require(pid_ < 0 && !args.empty(), "invalid child start");
    Env env = inherit ? host_environment() : Env{};
    for (const auto &[k, v] : additions)
        env[k] = v;
    Strings env_strings;
    for (const auto &[k, v] : env)
        env_strings.push_back(k + "=" + v);
    std::vector<char *> av, ep;
    for (const auto &s : args)
        av.push_back(const_cast<char *>(s.c_str()));
    for (auto &s : env_strings)
        ep.push_back(s.data());
    av.push_back(nullptr);
    ep.push_back(nullptr);
    posix_spawn_file_actions_t actions;
    check_spawn(posix_spawn_file_actions_init(&actions), "spawn actions init");
    struct ActionsGuard {
        posix_spawn_file_actions_t *p;
        ~ActionsGuard() {
            posix_spawn_file_actions_destroy(p);
        }
    } ag{&actions};
    posix_spawnattr_t attr;
    check_spawn(posix_spawnattr_init(&attr), "spawn attr init");
    struct AttrGuard {
        posix_spawnattr_t *p;
        ~AttrGuard() {
            posix_spawnattr_destroy(p);
        }
    } at{&attr};
    Fd null(open("/dev/null", O_RDWR | O_CLOEXEC));
    for (auto [src, dst] : {std::pair{input, 0}, {output, 1}, {error, 2}})
        check_spawn(posix_spawn_file_actions_adddup2(&actions, src < 0 ? null.value : src, dst),
                    "spawn dup2");
    if (group) {
        check_spawn(posix_spawnattr_setpgroup(&attr, *group), "spawn group");
        check_spawn(posix_spawnattr_setflags(&attr, POSIX_SPAWN_SETPGROUP), "spawn flags");
    }
    pid_t child;
    check_spawn(posix_spawnp(&child, av[0], &actions, &attr, av.data(), ep.data()), args[0].c_str());
    pid_ = child;
}
bool Child::running() {
    require(pid_ > 0, "unarmed child observer");
    if (status_)
        return false;
    int status;
    pid_t r;
    do {
        r = waitpid(pid_, &status, WNOHANG);
    } while (r < 0 && errno == EINTR);
    if (r < 0)
        system_error("waitpid");
    if (r == 0)
        return true;
    status_ = WIFEXITED(status) ? WEXITSTATUS(status) : 128 + WTERMSIG(status);
    return false;
}
bool Child::alive_pinned() const {
    // Leave an exited leader waitable until the final group signal. Its PID and
    // consequently its numeric PGID cannot be recycled while the child is pinned.
    require(owns_pid(), "process-group leader is no longer pinned");
    siginfo_t info{};
    int rc;
    do {
        rc = waitid(P_PID, static_cast<id_t>(pid_), &info, WEXITED | WNOHANG | WNOWAIT);
    } while (rc < 0 && errno == EINTR);
    if (rc < 0)
        system_error("waitid group leader");
    require(info.si_pid == 0 || info.si_pid == pid_, "waitid returned a different child");
    return info.si_pid == 0;
}
void Child::send(int sig) {
    require(pid_ > 0 && !status_, "signal requires an unreaped owned child");
    if (::kill(pid_, sig) < 0)
        system_error("signal owned child");
}
int Child::wait(double timeout) {
    auto end = now() + seconds(timeout);
    while (running()) {
        require(now() < end, "timed out waiting for owned child");
        sleep_ms(2);
    }
    return *status_;
}
void Child::terminate() {
    if (pid_ > 0 && running()) {
        if (::kill(pid_, SIGKILL) < 0 && errno != ESRCH)
            system_error("kill child");
        wait(5);
    }
}
Child::~Child() {
    try {
        terminate();
    } catch (...) {
    }
}
std::string command(const Strings &args, double timeout, const std::string &input) {
    TempDir dir;
    Fd out(open((dir.path / "out").c_str(), O_CREAT | O_RDWR | O_CLOEXEC, 0600));
    Fd err(open((dir.path / "err").c_str(), O_CREAT | O_RDWR | O_CLOEXEC, 0600));
    write_file(dir.path / "in", input);
    Fd in(open((dir.path / "in").c_str(), O_RDONLY | O_CLOEXEC));
    Child child;
    child.start(args, {}, out.value, err.value, {}, in.value);
    int code = child.wait(timeout);
    require(code == 0, args[0] + " failed (" + std::to_string(code) +
                           "): " + read_file(dir.path / "err").substr(0, 2048));
    return stripped(read_file(dir.path / "out"));
}
// Return this account's random host key, creating it once with owner-only permissions.
std::optional<std::string> host_key() {
    const char *xdg = std::getenv("XDG_STATE_HOME");
    const char *home = std::getenv("HOME");
    fs::path state;
    if (xdg && *xdg)
        state = xdg;
    else if (home && *home)
        state = fs::path(home) / ".local" / "state";
    else
        return std::nullopt;
    const fs::path dir = state / "cessatio";
    std::error_code ec;
    fs::create_directories(dir, ec);
    if (ec)
        return std::nullopt;
    fs::permissions(dir, fs::perms::owner_all, fs::perm_options::replace, ec);
    const fs::path path = dir / "host-key";
    int fd = ::open(path.c_str(), O_WRONLY | O_CREAT | O_EXCL | O_CLOEXEC, 0600);
    if (fd >= 0) {
        const std::string key = hex_random(32) + "\n";
        const bool written = ::write(fd, key.data(), key.size()) == static_cast<ssize_t>(key.size());
        ::close(fd);
        if (!written)
            return std::nullopt;
    }
    for (int i = 0; i < 50; ++i) {
        std::ifstream in(path);
        std::string key;
        if (in >> key && key.size() == 64 &&
            std::all_of(key.begin(), key.end(), [](char c) { return std::isdigit(static_cast<unsigned char>(c)) || (c >= 'a' && c <= 'f'); }))
            return key;
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
    return std::nullopt;
}

// Keyed host identifier: stable for one account on one host, not reversible from the host name.
std::string hostname_hash(const std::string &hostname) {
    const std::string key = host_key().value_or(hex_random(32));
    return sha256(key + "\n" + hostname).substr(0, 16);
}

Json host() {
    struct utsname u{};
    if (uname(&u))
        system_error("uname");
    return {{"hostname_hash", hostname_hash(u.nodename)},
            {"system", u.sysname},
            {"release", u.release},
            {"machine", u.machine},
            {"python", "n/a"}};
}
bool private_ipv4(const std::string &address) {
    in_addr value{};
    if (inet_pton(AF_INET, address.c_str(), &value) != 1)
        return false;
    const uint32_t bits = ntohl(value.s_addr);
    return (bits >> 24) == 127 || (bits >> 24) == 10 || (bits >> 20) == 0xac1 || (bits >> 16) == 0xc0a8;
}
std::string architecture() {
    std::string machine = host().at("machine");
    return machine == "arm64" ? "aarch64" : machine;
}
std::string utc_now() {
    time_t t = time(nullptr);
    tm utc{};
    require(gmtime_r(&t, &utc), "UTC unavailable");
    char buf[32];
    require(strftime(buf, sizeof buf, "%Y-%m-%dT%H:%M:%SZ", &utc) > 0, "UTC formatting");
    return buf;
}
void Log::record(std::string source, std::string kind, Json data, Nanoseconds t) {
    std::lock_guard lock(mutex_);
    events_.push_back({{"source", source},
                       {"event_type", kind},
                       {"metadata", std::move(data)},
                       {"scenario", scenario},
                       {"t_ns", t < 0 ? now() : t}});
}
Json Log::snapshot(Nanoseconds cutoff) {
    std::lock_guard lock(mutex_);
    Json result = Json::array();
    for (const auto &e : events_)
        if (e.at("t_ns").get<Nanoseconds>() <= cutoff)
            result.push_back(e);
    std::stable_sort(result.begin(), result.end(),
                     [](auto &a, auto &b) { return a.at("t_ns") < b.at("t_ns"); });
    return result;
}
} // namespace cessatio
