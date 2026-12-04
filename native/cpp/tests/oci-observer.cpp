#include "../src/oci_observer.hpp"
#include <iostream>

using namespace cessatio;
template <typename F> void rejects(F f, const std::string &label) {
    try {
        f();
    } catch (const std::exception &) {
        return;
    }
    throw std::runtime_error("missing fail-closed check: " + label);
}
int main() {
    try {
        TempDir staging;
        const auto root = fs::canonical(staging.path) / "cg", proc = fs::canonical(staging.path) / "proc";
        const auto pid = 123;
        const std::string id(64, 'b');
        fs::create_directories(proc / "123");
        fs::create_directories(root);
        write_file(root / "cgroup.controllers", "cpu io\n");
        for (const auto &rel : Strings{"system.slice/docker-" + id + ".scope",
                                       "user.slice/libpod-" + id + ".scope", "kata_" + id}) {
            fs::create_directories(root / rel / "vcpu");
            write_file(proc / "123" / "cgroup", "0::/" + rel + "/vcpu\n");
            write_file(root / rel / "vcpu" / "cgroup.procs", "123\n");
            write_file(root / rel / "cgroup.events", "populated 1\n");
            Cgroup observer(root, proc);
            observer.arm(pid, id);
            require(observer.path() == root / rel && observer.alive(), "expected populated parent group");
            if (rel == "kata_" + id) {
                fs::create_directories(root / "kata_overhead" / id);
                write_file(root / "kata_overhead" / id / "cgroup.events", "populated 1\n");
                rejects([&] { observer.alive(); }, "split Kata overhead");
                write_file(root / "kata_overhead" / id / "cgroup.events", "populated 0\n");
            }
            write_file(root / rel / "cgroup.events", "populated 0\n");
            require(!observer.alive(), "expected empty cgroup");
            fs::remove(root / rel / "cgroup.events");
            rejects([&] { observer.alive(); }, "missing population file");
        }
        Json info = {{"HostConfig", {{"NetworkMode", "container:" + id}}}, {"State", {{"Pid", pid}}}};
        fs::create_symlink("/usr/local/bin/firecracker", proc / "123" / "exe");
        require(attest_cold_bridge(info, id, "devmapper", proc).at("vmm_process") == "firecracker",
                "cold bridge not attested");
        rejects([&] { attest_cold_bridge(info, std::string(64, 'c'), "devmapper", proc); },
                "wrong network namespace");
        fs::remove(proc / "123" / "exe");
        fs::create_symlink("/usr/bin/qemu", proc / "123" / "exe");
        rejects([&] { attest_cold_bridge(info, id, "devmapper", proc); }, "wrong VMM process");
        std::cout << "Docker, Podman, Kata cgroup and cold bridge checks passed.\n";
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
