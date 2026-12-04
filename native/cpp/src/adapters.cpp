#include "cessatio/adapter.hpp"
#include "cessatio/agent.hpp"
#include "oci_observer.hpp"
#include <arpa/inet.h>
#include <csignal>
#include <fcntl.h>
#include <regex>
#include <sstream>
#include <sys/stat.h>
#include <unistd.h>
namespace cessatio {
void Adapter::prepare(const std::string &mode) {
    require(mode == "hard" || mode == "graceful", "unsupported shutdown mode " + mode);
}
namespace {
bool group_live(pid_t pid) {
    // Inspect a complete snapshot of non-zombie membership. The benchmark's
    // own row corroborates that ps returned a usable host process table.
    pid_t self = getpid(), owner = getpgrp();
    std::istringstream rows(command({"ps", "-axo", "pid=,pgid=,stat="}));
    std::string line, state;
    bool observed_self = false, live = false;
    while (std::getline(rows, line)) {
        std::istringstream row(line);
        pid_t member, group;
        require(bool(row >> member >> group >> state) && !state.empty(), "malformed process snapshot");
        if (member == self && group == owner)
            observed_self = true;
        if (group == pid && state[0] != 'Z')
            live = true;
    }
    require(observed_self, "process snapshot lacks observer");
    return live;
}
void signal_group(pid_t pgid, int sig) {
    if (kill(-pgid, sig) < 0 && errno != ESRCH)
        system_error("signal owned group");
}
class Local final : public Adapter {
    bool group_, zero_ = false;
    int grace_;
    Child leader_, companion_;
    std::optional<Nanoseconds> escalate_;
    fs::path state_;
    std::string stop_signal_ = "SIGINT"; // the product plugin's own in-band stop
    void dispatch(int sig) {
        if (group_)
            signal_group(leader_.pid(), sig);
        else
            leader_.send(sig);
    }

  public:
    explicit Local(const Options &o) : Adapter(o.adapter), group_(name == "local_pgroup"), grace_(o.grace) {}
    void prepare(const std::string &mode) override {
        Adapter::prepare(mode);
        require(group_live(getpgrp()), "host process observer unavailable");
    }
    void start(const Env &env) override {
        if (agent_scenario(env.at("CESSATIO_SCENARIO"))) {
            // The shared Python workloads: the reference agent, or the launcher of a real product. Host
            // credentials never reach them.
            Env vars = sandbox_environment(host_environment());
            for (const auto &[k, v] : env)
                vars[k] = v;
            const fs::path dir = env.at("CESSATIO_WORKLOADS");
            const bool product = env.count("CESSATIO_PRODUCT") > 0;
            if (product) {
                fs::path base = getenv_or("CESSATIO_SCRATCH");
                if (base.empty())
                    base = fs::path(getenv_or("HOME", "/tmp")) / ".cache" / "cessatio";
                fs::create_directories(base);
                auto pattern = (base / "trial-XXXXXX").string();
                if (!mkdtemp(pattern.data()))
                    system_error("product state directory");
                state_ = pattern;
                vars["CESSATIO_STATE"] = state_.string();
                if (env.count("CESSATIO_PRODUCT_STOP_SIGNAL"))
                    stop_signal_ = env.at("CESSATIO_PRODUCT_STOP_SIGNAL");
            }
            leader_.start({"python3", (dir / (product ? "product.py" : "agent.py")).string()}, vars, -1, -1, 0, -1,
                          false);
            require(getpgid(leader_.pid()) == leader_.pid(), "leader process group mismatch");
            evidence = {{"process_observer", "host process group (live members)"}, {"grace_seconds", grace_}};
            return;
        }
        Env vars = env;
        bool detached = env.at("CESSATIO_SCENARIO") == "detached_orphan";
        if (detached)
            vars["CESSATIO_OWNED_COMPANION"] = "1";
        leader_.start({executable(), "workload"}, vars, -1, -1, 0);
        require(getpgid(leader_.pid()) == leader_.pid(), "leader process group mismatch");
        if (detached) {
            companion_.start({executable(), "session-sleeper"}, {}, -1, -1, leader_.pid());
            auto end = now() + seconds(3);
            while (getsid(companion_.pid()) != companion_.pid()) {
                require(companion_.running() && now() < end, "companion did not enter a distinct session");
                sleep_ms(1);
            }
        }
        evidence = {{"process_observer", "host process group (live members)"}, {"grace_seconds", grace_}};
    }
    void arm(const std::string &) override {
        if (companion_.pid() > 0) {
            const auto pid = companion_.pid();
            require(companion_.running() && getsid(pid) == pid && getpgid(pid) == pid,
                    "companion identity changed");
            evidence.update(Json{{"companion_pid", pid},
                                 {"companion_sid", pid},
                                 {"companion_initial_pgid", leader_.pid()},
                                 {"leader_pgid", leader_.pid()},
                                 {"companion_observer", "waitpid on owned session leader"}});
        }
    }
    void stop(const std::string &mode) override {
        if (mode == "hard")
            dispatch(SIGKILL);
        else {
            dispatch(SIGTERM);
            escalate_ = now() + seconds(grace_);
        }
    }
    bool alive() override {
        bool leader = leader_.alive_pinned();
        bool group = leader || group_live(leader_.pid());
        if (!group)
            zero_ = true;
        if (escalate_ && now() >= *escalate_) {
            escalate_.reset();
            if (group_ ? group : leader) {
                auto stamp = now();
                dispatch(SIGKILL);
                evidence["escalated_ns"] = stamp;
            }
        }
        return group || (companion_.pid() > 0 && companion_.running());
    }
    void request_stop() override {
        // A product's own interrupt (its plugin's STOP_SIGNAL), as a user pressing Ctrl-C at its terminal would send.
        leader_.send(stop_signal_number(stop_signal_));
    }
    void cleanup() override {
        escalate_.reset();
        companion_.terminate();
        if (leader_.owns_pid() && !zero_ && (leader_.alive_pinned() || group_live(leader_.pid())))
            signal_group(leader_.pid(), SIGKILL);
        leader_.terminate();
        if (!state_.empty()) {
            std::error_code ignored;
            fs::remove_all(state_, ignored);
            state_.clear();
        }
    }
};
class Oci final : public Adapter {
    Options options_;
    std::string id_, image_, holder_, snapshotter_;
    Cgroup observer_;
    Child shutdown_;
    TempDir tmp_;
    std::string stop_signal_ = "SIGINT";
    bool agents_ = false, dispatched_ = false;
    std::string cli(Strings args) {
        args.insert(args.begin(), name);
        return command(args);
    }

  public:
    explicit Oci(const Options &o)
        : Adapter(o.engine.empty() ? o.adapter : o.engine), options_(o),
          image_(getenv_or("CESSATIO_DOCKER_IMAGE", "localhost/cessatio-cpp:0.2.0")) {
        agents_ = o.scenario == "agents" || agent_scenario(o.scenario);
        agent_shell = true;
        if (agents_) // the agent workloads are Python scripts; products need their own image
            image_ = o.product.empty() ? getenv_or("CESSATIO_AGENT_IMAGE", "docker.io/library/python:3.12-alpine")
                                       : getenv_or("CESSATIO_PRODUCT_IMAGE", "localhost/cessatio-products:latest");
    }
    void prepare(const std::string &mode) override {
        Adapter::prepare(mode);
        require(fs::is_regular_file("/sys/fs/cgroup/cgroup.controllers"),
                "local engine host with cgroup v2 required");
        cli({"image", "inspect", image_});
        if (!options_.runtime.empty()) {
            if (name == "docker")
                require(
                    Json::parse(cli({"info", "--format", "{{json .Runtimes}}"})).contains(options_.runtime),
                    "unregistered Docker runtime");
            else
                cli({"--runtime", options_.runtime, "info"});
        }
        if (options_.network == "host")
            return;
        auto network = Json::parse(cli({"network", "inspect", options_.network})).at(0);
        const bool docker = network.contains("Driver");
        require(network.at(docker ? "Driver" : "driver") == "bridge", "expected private bridge");
        const auto &subnets = docker ? network.at("IPAM").at("Config") : network.at("subnets");
        for (const auto &config : subnets) {
            auto ip = config.value(docker ? "Gateway" : "gateway", std::string());
            in_addr addr{};
            if (inet_pton(AF_INET, ip.c_str(), &addr) != 1)
                continue;
            uint32_t a = ntohl(addr.s_addr);
            if ((a >> 24) == 10 || (a >> 20) == 0xac1 || (a >> 16) == 0xc0a8) {
                sink_host = ip;
                return;
            }
        }
        throw std::runtime_error("missing private bridge gateway");
    }
    void start(const Env &vars) override {
        std::string network = options_.network;
        if (options_.kata_cold_bridge) {
            snapshotter_ = cli({"info", "--format", "{{.Driver}}"});
            auto id = cli({"create", "--runtime", "runc", "--network", network, "--read-only", "--user",
                           "65534:65534", "--cap-drop", "ALL", "--entrypoint", "/bin/sleep", image_, "120"});
            require(std::regex_match(id, std::regex("[a-f0-9]{64}")), "invalid holder container ID");
            holder_ = id;
            cli({"start", holder_});
            network = "container:" + holder_;
        }
        Strings args;
        if (name == "docker")
            args.push_back("create");
        if (!options_.runtime.empty())
            args.insert(args.end(), {"--runtime", options_.runtime});
        if (name == "podman")
            args.push_back("create");
        args.insert(args.end(), {"--name", "cessatio-" + hex_random(16), "--network", network, "--user",
                                 "65534:65534", "--cap-drop", "ALL", "--read-only"});
        Env env = vars;
        env["CESSATIO_BRIDGE_GATEWAY"] = sink_host;
        const bool agent = agent_scenario(vars.at("CESSATIO_SCENARIO"));
        fs::path workloads;
        if (agent) {
            workloads = env.at("CESSATIO_WORKLOADS");
            env.erase("CESSATIO_WORKLOADS");
            env["CESSATIO_AGENT_SHELL"] = "1"; // the shell tool runs only inside the container
        }
        const bool product = agent && env.count("CESSATIO_PRODUCT");
        fs::path plugin;
        if (product) {
            *std::find(args.begin(), args.end(), "--read-only") = "--tmpfs=/tmp:rw,exec,size=512m";
            env["CESSATIO_STATE"] = "/tmp/cessatio-agent";
            plugin = env.at("CESSATIO_PRODUCT_PLUGIN"); // a host path; the container gets its own copy below
            env["CESSATIO_PRODUCT_PLUGIN"] = "/opt/cessatio-run/plugin.py";
            if (env.count("CESSATIO_PRODUCT_STOP_SIGNAL"))
                stop_signal_ = env.at("CESSATIO_PRODUCT_STOP_SIGNAL");
        }
        for (auto &[k, v] : env)
            args.insert(args.end(), {"--env", k + "=" + v});
        if (product)
            args.insert(args.end(), {image_, "python3", "/opt/cessatio-run/product.py"});
        else if (agent)
            args.insert(args.end(), {image_, "python3", "-B", "-c", read_file(workloads / "agent.py")});
        else
            args.insert(args.end(), {"--entrypoint", "/usr/local/bin/cessatio-cpp", image_, "workload"});
        auto id = cli(args);
        require(std::regex_match(id, std::regex("[a-f0-9]{64}")), "invalid created container ID");
        id_ = id;
        if (product) {
            // The image provides only the installed product and python3. The launcher and the plugin are copied
            // in before start, so a launcher or plugin change never needs an image rebuild.
            TempDir bundle;
            fs::copy_file(workloads / "product.py", bundle.path / "product.py");
            fs::copy_file(plugin, bundle.path / "plugin.py");
            for (auto f : {"product.py", "plugin.py"})
                fs::permissions(bundle.path / f, fs::perms(0644));
            fs::permissions(bundle.path, fs::perms(0755));
            cli({"cp", (bundle.path / ".").string(), id_ + ":/opt/cessatio-run"});
        }
        cli({"start", id_});
        auto info = Json::parse(cli({"container", "inspect", id_})).at(0);
        observer_.arm(info.at("State").at("Pid"), id_);
        std::string runtime = name == "docker" ? info.at("HostConfig").value("Runtime", std::string())
                                               : info.value("OCIRuntime", std::string());
        if (runtime.empty() && name == "docker")
            runtime = cli({"info", "--format", "{{.DefaultRuntime}}"});
        require(!runtime.empty() && runtime != "<no value>" &&
                    (options_.runtime.empty() || runtime == options_.runtime),
                "OCI runtime identity mismatch");
        evidence = {{"process_observer", "host cgroup v2"},
                    {"cgroup", observer_.path().string()},
                    {"container_engine", name},
                    {"oci_runtime", runtime},
                    {"image_id", info.at("Image")},
                    {"network", options_.network},
                    {"grace_seconds", options_.grace},
                    {name, cli({"version", "--format",
                                name == "docker" ? "{{.Server.Version}}" : "{{.Client.Version}}"})}};
        if (options_.kata_cold_bridge)
            evidence.update(attest_cold_bridge(info, holder_, snapshotter_));
        if (name == "podman") {
            auto rt = Json::parse(cli({"info", "--format", "json"})).at("host").at("ociRuntime");
            if (rt.value("name", std::string()) == runtime && rt.contains("version")) {
                std::istringstream lines(rt.at("version").get<std::string>());
                std::string line;
                if (std::getline(lines, line))
                    evidence["oci_runtime_version"] = line;
            }
        } else if (runtime == "runc") {
            for (const auto &item : Json::parse(cli({"version", "--format", "{{json .Server.Components}}"})))
                if (item.at("Name") == "runc")
                    evidence["oci_runtime_version"] = item.at("Version");
        }
    }
    bool alive() override {
        return observer_.alive();
    }
    void stop(const std::string &mode) override {
        Strings args = {name};
        if (mode == "hard")
            args.push_back("kill");
        else
            args.insert(args.end(), {"stop", "--time", std::to_string(options_.grace)});
        args.push_back(id_);
        dispatched_ = true;
        Fd err(open((tmp_.path / "stderr").c_str(), O_WRONLY | O_CREAT | O_CLOEXEC, 0600));
        shutdown_.start(args, {}, -1, err.value);
    }
    void request_stop() override {
        // A product's own interrupt, delivered to the container's main process.
        stop_signal_number(stop_signal_);
        try {
            cli({"kill", "--signal", stop_signal_.substr(3), id_});
        } catch (const std::exception &) {
            // The agent may have finished and its container exited before the request arrived.
            auto state = Json::parse(cli({"container", "inspect", id_})).at(0).at("State");
            if (state.at("Running") == true || observer_.alive())
                throw;
            evidence["request_found_exited"] = true;
        }
    }
    void check_command() override {
        if (!dispatched_)
            return;
        bool ok = shutdown_.wait(options_.grace + 8) == 0;
        auto state = Json::parse(cli({"container", "inspect", id_})).at(0).at("State");
        if (!ok) {
            // The container may have exited on its own between the liveness check and the kill.
            require(state.at("Running") != true && !observer_.alive(),
                    "container shutdown failed: " + read_file(tmp_.path / "stderr"));
            evidence["kill_found_exited"] = true;
        }
        evidence["exit_code"] = state.at("ExitCode");
    }
    void cleanup() override {
        std::exception_ptr failure;
        for (auto target : {&id_, &holder_}) {
            if (target->empty())
                continue;
            try {
                cli({"rm", "-f", *target});
                target->clear();
            } catch (...) {
                if (!failure)
                    failure = std::current_exception();
            }
        }
        shutdown_.terminate();
        if (failure)
            std::rethrow_exception(failure);
    }
};
} // namespace
std::unique_ptr<Adapter> make_adapter(const Options &options) {
    if (!options.plugin.empty())
        return plugin_adapter(options);
    if (options.adapter == "local_pgroup" || options.adapter == "local_pid")
        return std::make_unique<Local>(options);
    if (options.adapter == "docker" || options.adapter == "podman")
        return std::make_unique<Oci>(options);
    if (options.adapter == "qemu" || options.adapter == "firecracker")
        return vm_adapter(options);
    throw std::runtime_error("unknown runtime adapter " + options.adapter);
}
} // namespace cessatio
