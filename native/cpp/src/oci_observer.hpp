#pragma once
#include <cerrno>
#include "cessatio/core.hpp"
#include <fcntl.h>
#include <regex>
#include <sstream>
#include <sys/stat.h>
#include <unistd.h>
namespace cessatio {
struct Identity {
    dev_t dev;
    ino_t ino;
    explicit Identity(const fs::path &p) {
        struct stat s{};
        if (stat(p.c_str(), &s))
            system_error("stat cgroup " + p.string());
        dev = s.st_dev;
        ino = s.st_ino;
    }
    bool operator==(const Identity &rhs) const {
        return dev == rhs.dev && ino == rhs.ino;
    }
};
class Cgroup {
    fs::path root_, proc_, path_, overhead_;
    std::optional<Identity> root_id_, group_id_;
    Fd fd_;
    static bool populated(const fs::path &path) {
        std::string text;
        {
            int fd = ::open((path / "cgroup.events").c_str(), O_RDONLY | O_CLOEXEC);
            char buf[512];
            ssize_t n = fd < 0 ? -1 : ::read(fd, buf, sizeof buf);
            int err = errno;
            if (fd >= 0)
                ::close(fd);
            // ENODEV: the kernel is removing the group, which it does only once the group is empty.
            if (n < 0 && err == ENODEV)
                return false;
            require(n >= 0, "cannot read " + (path / "cgroup.events").string());
            text.assign(buf, static_cast<size_t>(n));
        }
        std::istringstream lines(text);
        std::string key, value;
        while (lines >> key >> value)
            if (key == "populated") {
                require(value == "0" || value == "1", "invalid cgroup population");
                return value == "1";
            }
        throw std::runtime_error("missing cgroup population");
    }

  public:
    explicit Cgroup(fs::path root = "/sys/fs/cgroup", fs::path proc = "/proc")
        : root_(std::move(root)), proc_(std::move(proc)) {}
    void arm(int pid, const std::string &id) {
        require(std::regex_match(id, std::regex("[a-f0-9]{64}")) && pid > 0, "invalid OCI identity");
        require(fs::is_regular_file(root_ / "cgroup.controllers"), "missing cgroup v2 mount");
        std::istringstream in(read_file(proc_ / std::to_string(pid) / "cgroup"));
        std::string line;
        fs::path leaf;
        while (std::getline(in, line))
            if (line.rfind("0::/", 0) == 0) {
                require(leaf.empty(), "multiple unified cgroups");
                leaf = fs::canonical(root_ / line.substr(4));
            }
        require(!leaf.empty() && leaf.string().rfind(root_.string() + "/", 0) == 0, "invalid cgroup leaf");
        Strings names = {id, "docker-" + id + ".scope", "libpod-" + id + ".scope",
                         "cri-containerd-" + id + ".scope", "kata_" + id};
        for (auto p = leaf; p != root_; p = p.parent_path()) {
            if (std::find(names.begin(), names.end(), p.filename().string()) != names.end()) {
                require(path_.empty(), "ambiguous container cgroup");
                path_ = p;
            }
        }
        require(!path_.empty() && path_.parent_path() != root_ / "kata_overhead",
                "whole sandbox cgroup required");
        if (path_.filename() == "kata_" + id)
            overhead_ = root_ / "kata_overhead" / id;
        std::istringstream members(read_file(leaf / "cgroup.procs"));
        int member;
        bool found = false;
        while (members >> member)
            found |= member == pid;
        require(found, "container leader missing from cgroup");
        root_id_.emplace(root_);
        group_id_.emplace(path_);
        fd_ = Fd(open(path_.c_str(), O_RDONLY | O_DIRECTORY | O_CLOEXEC));
        require(alive(), "container cgroup already empty");
    }
    fs::path path() const {
        return path_;
    }
    bool alive() {
        require(root_id_ && *root_id_ == Identity(root_) && fs::is_regular_file(root_ / "cgroup.controllers"),
                "cgroup mount changed");
        if (!overhead_.empty() && fs::exists(overhead_))
            require(!populated(overhead_), "populated Kata overhead group");
        if (fs::exists(path_)) {
            require(*group_id_ == Identity(path_), "observed cgroup replaced");
            try {
                return populated(path_);
            } catch (...) {
                if (fs::exists(path_))
                    throw;
            }
        }
        auto target = fs::read_symlink("/proc/self/fd/" + std::to_string(fd_.value)).string();
        require(target == path_.string() + " (deleted)", "observed cgroup moved or unavailable");
        return false;
    }
};
inline Json attest_cold_bridge(const Json &info, const std::string &holder, const std::string &snapshotter,
                               const fs::path &proc = "/proc") {
    require(info.at("HostConfig").at("NetworkMode") == "container:" + holder,
            "Kata sandbox network namespace mismatch");
    const auto pid = info.at("State").at("Pid").get<int>();
    require(pid > 0 && fs::read_symlink(proc / std::to_string(pid) / "exe").filename() == "firecracker",
            "Kata sandbox leader is not Firecracker");
    require(!snapshotter.empty(), "Docker snapshotter missing");
    return {{"network", "private Docker bridge, pre-attached namespace"},
            {"vmm_process", "firecracker"},
            {"snapshotter", snapshotter}};
}
} // namespace cessatio
