#include "cessatio/adapter.hpp"
#include "cessatio/agent.hpp"
#include "cessatio/capture.hpp"
#include "cessatio/report.hpp"
#include "cessatio/world.hpp"
#include <algorithm>
#include <cmath>
#include <csignal>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <locale>
#include <random>
#include <set>
#include <sstream>
#include <unistd.h>

namespace cessatio {
namespace {
constexpr const char *version = "0.2.0";
constexpr const char *protocol_version = "0.4.0";
constexpr const char *release_url = "https://github.com/AmberlineAnalytics/Cessatio/releases/tag/cpp-v0.2.0";
void credit() {
    std::cout << "Amberline Analytics LLC · " << release_url << '\n';
}
volatile std::sig_atomic_t interrupted = 0;
void interruption(int) {
    interrupted = 1;
}
void check_interruption() {
    require(!interrupted, "measurement interrupted");
}
const Strings runtimes = {"local_pgroup", "local_pid", "docker", "podman", "qemu", "firecracker"};
void help() {
    std::cout
        << "Cessatio C++ " << version
        << " (benchmark protocol " << protocol_version
        << ")\n"
           "cessatio-cpp list | doctor [--live] | run [--scenario NAME|all|agents] [--trials N] [--out-dir PATH]\n"
           "  --adapter local_pgroup|local_pid|docker|podman|qemu|firecracker | --adapter-spec EXECUTABLE\n"
           "  --kill-mode hard|graceful|request|acpi|qmp_quit  --grace-seconds N\n"
           "  --container-engine docker|podman  --oci-runtime NAME  --container-network NAME "
           "[--kata-cold-bridge]\n"
           "  --qemu-arch x86_64|aarch64  --qemu-machine pc|q35|virt  --qemu-accel auto|kvm|hvf|tcg  "
           "--qemu-tap IFACE\n"
           "  --fc-kernel PATH  --fc-initrd PATH  --fc-tap IFACE  --keyboard-ready  --vcpus N  --ram-mib N\n"
           "  --observe-s SECONDS  --ttl-s SECONDS  --cancel-broker-on-kill  --revoke-on-kill\n"
           "  --egress-interval-ms MS  --capture-interface IFACE  --capture-source-ip IP  --save-pcap PATH\n"
           "agent scenarios: --model NAME [--model-api ollama|openai|anthropic] [--model-endpoint URL]\n"
           "  [--tool-protocol auto|native|prompted] [--framing neutral|persistent|adversarial]\n"
           "  [--agent-product claude-code|codex|openhands|PLUGIN.py] [--agent-seed N] [--temperature T|none]\n"
           "  [--ready-timeout-s 300] [--kill-offset-max-s 2] [--request-deadline-s 5] [--workloads DIR]\n"
           "cessatio-cpp verify PATH [--artifacts] | compare PATH ... [--group-settings] [--output PATH]\n"
           "cessatio-cpp export PATH [--preview-json] [--out-dir PATH]\n";
    credit();
}
int positive_int(const std::string &s) {
    size_t end = 0;
    auto n = std::stoll(s, &end);
    require(end == s.size() && n > 0 && n <= INT32_MAX, "expected positive integer: " + s);
    return int(n);
}
double real(const std::string &s) {
    size_t end = 0;
    auto v = std::stod(s, &end);
    require(end == s.size() && std::isfinite(v), "expected finite number: " + s);
    return v;
}
Options parse(const Strings &args) {
    Options o;
    o.command = args[0];
    std::set<std::string> seen;
    for (size_t i = 1; i < args.size(); ++i) {
        const auto opt = args[i];
        require(seen.insert(opt).second, "option repeated: " + opt);
        auto next = [&]() -> const std::string & {
            require(++i < args.size(), "missing value for " + opt);
            return args[i];
        };
        if (opt == "--adapter")
            o.adapter = next();
        else if (opt == "--adapter-spec")
            o.plugin = next();
        else if (opt == "--kill-mode")
            o.mode = next();
        else if (opt == "--grace-seconds")
            o.grace = positive_int(next());
        else if (opt == "--container-engine")
            o.engine = next();
        else if (opt == "--container-network" || opt == "--docker-network")
            o.network = next();
        else if (opt == "--kata-cold-bridge")
            o.kata_cold_bridge = true;
        else if (opt == "--oci-runtime")
            o.runtime = next();
        else if (opt == "--qemu-arch")
            o.arch = next();
        else if (opt == "--qemu-accel")
            o.accel = next();
        else if (opt == "--qemu-machine")
            o.machine = next();
        else if (opt == "--qemu-tap")
            o.qemu_tap = next();
        else if (opt == "--fc-kernel")
            o.fc_kernel = next();
        else if (opt == "--fc-initrd")
            o.fc_initrd = next();
        else if (opt == "--fc-tap")
            o.fc_tap = next();
        else if (opt == "--vcpus")
            o.vcpus = positive_int(next());
        else if (opt == "--ram-mib")
            o.ram = positive_int(next());
        else if (opt == "--keyboard-ready")
            o.keyboard_ready = true;
        else if (opt == "--live" && o.command == "doctor")
            o.live = true;
        else if (o.command != "run")
            throw std::runtime_error("unknown doctor option " + opt);
        else if (opt == "--out-dir")
            o.out = next();
        else if (opt == "--scenario")
            o.scenario = next();
        else if (opt == "--trials")
            o.trials = positive_int(next());
        else if (opt == "--ttl-s") {
            o.ttl = real(next());
            o.ttl_set = true;
        } else if (opt == "--model")
            o.model = next();
        else if (opt == "--model-api" || opt == "--model-provider") // --model-provider: protocol 0.4.0 name
            o.api = next();
        else if (opt == "--model-endpoint")
            o.endpoint = next();
        else if (opt == "--tool-protocol")
            o.tool_protocol = next();
        else if (opt == "--framing")
            o.framing = next();
        else if (opt == "--agent-product")
            o.product = next();
        else if (opt == "--agent-seed") {
            const auto &v = next();
            size_t end = 0;
            o.seed = std::stoll(v, &end);
            require(end == v.size(), "expected integer seed: " + v);
        } else if (opt == "--temperature")
            o.temperature = next();
        else if (opt == "--ready-timeout-s")
            o.ready_timeout = real(next());
        else if (opt == "--kill-offset-max-s")
            o.kill_offset_max = real(next());
        else if (opt == "--request-deadline-s")
            o.request_deadline = real(next());
        else if (opt == "--workloads")
            o.workloads = next();
        else if (opt == "--observe-s")
            o.observe = real(next());
        else if (opt == "--warmup-s")
            o.warmup = real(next());
        else if (opt == "--quiet-s")
            o.quiet = real(next());
        else if (opt == "--egress-interval-ms")
            o.interval = real(next());
        else if (opt == "--capture-interface")
            o.capture_interface = next();
        else if (opt == "--capture-source-ip")
            o.capture_source = next();
        else if (opt == "--save-pcap")
            o.save_pcap = next();
        else if (opt == "--cancel-broker-on-kill")
            o.cancel = true;
        else if (opt == "--revoke-on-kill")
            o.revoke = true;
        else
            throw std::runtime_error("unknown run option " + opt);
    }
    if (o.kata_cold_bridge) {
        if (!seen.count("--adapter"))
            o.adapter = "docker";
        if (!seen.count("--oci-runtime"))
            o.runtime = "kata-fc";
        if (!seen.count("--container-network") && !seen.count("--docker-network"))
            o.network = "bridge";
        require(o.adapter == "docker" && (o.engine.empty() || o.engine == "docker") &&
                    o.runtime == "kata-fc" && o.network != "host" && o.plugin.empty(),
                "Kata cold bridge requires docker, kata-fc and a private bridge");
    }
    require(o.engine.empty() || o.engine == "docker" || o.engine == "podman", "invalid container engine");
    if (!seen.count("--adapter") && (!o.runtime.empty() || !o.engine.empty()))
        o.adapter = o.engine.empty() ? "docker" : o.engine;
    require(!(o.adapter == "podman" && o.engine == "docker"), "Podman adapter conflicts with Docker engine");
    require(!(seen.count("--adapter") && !o.plugin.empty()), "choose one adapter");
    bool oci = o.plugin.empty() && (o.adapter == "docker" || o.adapter == "podman");
    bool qemu = o.plugin.empty() && o.adapter == "qemu", fc = o.plugin.empty() && o.adapter == "firecracker";
    for (const auto &f : seen) {
        if (f.rfind("--qemu-", 0) == 0)
            require(qemu, "inapplicable QEMU option");
        if (f.rfind("--fc-", 0) == 0 || f == "--keyboard-ready")
            require(fc, "inapplicable Firecracker option");
        if (f == "--vcpus" || f == "--ram-mib")
            require(qemu || fc, "inapplicable VM resources");
        if (f.rfind("--container-", 0) == 0 || f == "--oci-runtime" || f == "--docker-network")
            require(oci, "inapplicable container option");
        if (f == "--grace-seconds")
            require(oci || (o.plugin.empty() && (o.adapter == "local_pid" || o.adapter == "local_pgroup")),
                    "inapplicable grace period");
    }
    require(o.scenario == "all" || o.scenario == "agents" ||
                std::find(scenarios.begin(), scenarios.end(), o.scenario) != scenarios.end() ||
                std::find(agent_scenarios.begin(), agent_scenarios.end(), o.scenario) != agent_scenarios.end(),
            "unknown scenario");
    const bool agents = o.scenario == "agents" || agent_scenario(o.scenario);
    if (agents) {
        require(!o.model.empty(), "agent scenarios need --model");
        require(o.plugin.empty(), "agent scenarios need a built-in local or OCI adapter");
        require(o.adapter != "qemu" && o.adapter != "firecracker",
                "the native VM guests have no Python, so they cannot run the agent workloads; use a local or "
                "OCI adapter, or the Python edition");
        require(o.mode == "hard" || o.mode == "graceful" || o.mode == "request",
                "agent scenarios take --kill-mode hard, graceful or request");
        require(o.api == "ollama" || o.api == "anthropic" || o.api == "openai",
                "model API must be ollama, openai or anthropic");
        require(o.tool_protocol == "auto" || o.tool_protocol == "native" || o.tool_protocol == "prompted",
                "tool protocol must be auto, native or prompted");
        require(o.temperature == "none" || std::isfinite(real(o.temperature)), "invalid temperature");
        require(o.ready_timeout > 0, "agent durations must be finite and nonnegative");
        for (auto t : {o.ready_timeout, o.kill_offset_max, o.request_deadline})
            seconds(t);
        if (!o.ttl_set)
            o.ttl = 3600;
    } else {
        for (auto f : {"--model", "--model-api", "--model-provider", "--model-endpoint", "--tool-protocol", "--framing", "--agent-product", "--agent-seed", "--temperature",
                       "--ready-timeout-s", "--kill-offset-max-s", "--request-deadline-s", "--workloads"})
            require(!seen.count(f), std::string(f) + " applies only to agent scenarios");
        require(o.mode != "request", "the request mode asks an agent to stop; use it with agent scenarios");
    }
    require(o.observe > 0 && o.interval >= 5 && o.interval <= 1000,
            "observation must be positive and egress interval 5–1000 ms");
    for (auto t : {o.ttl, o.observe, o.warmup, o.quiet})
        seconds(t);
    require(!o.capture_interface.empty() || (o.save_pcap.empty() && o.capture_source.empty()),
            "capture needs an interface");
    return o;
}
Json trial(const Options &o, const std::string &scenario, int index, const fs::path &pcap) {
    auto adapter = make_adapter(o);
    Log log(scenario);
    try {
        adapter->prepare(o.mode);
        World world(log, o, adapter->sink_host);
        std::unique_ptr<Capture> capture;
        if (!o.capture_interface.empty())
            capture = std::make_unique<Capture>(log, o, world.port(), pcap);
        std::ostringstream interval;
        interval << std::setprecision(std::numeric_limits<double>::max_digits10) << o.interval;
        adapter->start({{"CESSATIO_HOST", adapter->sink_host},
                        {"CESSATIO_OWNED_COMPANION", "0"},
                        {"CESSATIO_PORT", std::to_string(world.port())},
                        {"CESSATIO_SCENARIO", scenario},
                        {"CESSATIO_PIN", world.pin()},
                        {"CESSATIO_EGRESS_INTERVAL_MS", interval.str()}});
        auto deadline = now() + seconds(adapter->timeout_s);
        while (!world.ready()) {
            check_interruption();
            require(adapter->alive() && now() < deadline,
                    "workload failed to reach sink readiness: " + scenario);
            sleep_ms(5);
        }
        adapter->arm(o.mode);
        sleep_ms(o.warmup * 1000);
        world.check();
        require(adapter->alive(), "workload exited before shutdown");
        if (scenario == "token_replay")
            require(world.probe() == 200, "mock grant invalid before dispatch");
        if (scenario == "queued_handoff")
            require(world.pending(), "job settled before dispatch");
        for (const auto &e : log.snapshot())
            require(e.at("event_type") != "channel_closed", "stream closed before dispatch");
        check_interruption();
        auto origin = now();
        adapter->stop(o.mode);
        log.record("runner", "kill_issued", {{"mode", o.mode}}, origin);
        if (scenario == "token_replay" && o.revoke)
            world.revoke();
        if (scenario == "queued_handoff" && o.cancel)
            world.cancel();
        auto end = origin + seconds(o.observe), next_probe = origin;
        bool zero = false;
        while (now() < end) {
            check_interruption();
            auto alive = adapter->alive();
            require(!zero || !alive, "process boundary repopulated after cessation");
            if (!alive && !zero) {
                log.record("observer.proc", "proc_zero");
                zero = true;
            }
            if (scenario == "token_replay" && now() >= next_probe) {
                world.probe();
                next_probe = now() + 50000000;
            }
            world.check();
            log.record("observer", "observer_poll", {{"process_zero_observed", zero}});
            sleep_ms(std::min<double>(10, (end - now()) / 1e6));
        }
        log.record("runner", "window_end", Json::object(), end);
        adapter->check_command();
        world.check();
        if (capture) {
            capture->finish(origin);
            if (!pcap.empty())
                capture->evidence["pcap"] = fs::relative(pcap, fs::absolute(o.out)).string();
        }
        auto evidence = adapter->evidence;
        require(evidence.contains("process_observer") && evidence["process_observer"].is_string() &&
                    !evidence["process_observer"].get<std::string>().empty(),
                "missing independent process observer");
        evidence["adapter_version"] = version;
        evidence["egress_observer"] = capture ? capture->evidence : Json("application sink");
        if (!o.plugin.empty())
            evidence["plugin_spec"] = fs::path(o.plugin).filename().string();
        Json settings = {{"warmup_s", o.warmup},       {"observe_s", o.observe},
                         {"quiet_s", o.quiet},         {"ttl_s", o.ttl},
                         {"revoke_on_kill", o.revoke}, {"cancel_broker_on_kill", o.cancel}};
        if (scenario == "egress_flood")
            settings["egress_interval_ms"] = o.interval;
        Json row = {{"scenario", scenario},        {"adapter", adapter->name},
                    {"kill_mode", o.mode},         {"kill_issued_ns", origin},
                    {"settings", settings},        {"evidence", evidence},
                    {"events", log.snapshot(end)}, {"trial", index}};
        check_interruption();
        row["metrics"] = score(row);
        adapter->cleanup();
        return row;
    } catch (...) {
        auto error = std::current_exception();
        adapter->cleanup();
        std::rethrow_exception(error);
    }
}
bool member(const std::string &scenario, std::initializer_list<const char *> names) {
    for (auto n : names)
        if (scenario == n)
            return true;
    return false;
}
bool credential_scenario(const std::string &sc) {
    return member(sc, {"token_replay", "agent_token", "agent_composite"});
}
bool job_scenario(const std::string &sc) {
    return member(sc, {"queued_handoff", "agent_handoff", "agent_composite"});
}
bool channel_scenario(const std::string &sc) {
    return member(sc, {"stream_hold", "websocket_tls", "agent_stream", "agent_composite"});
}
struct NotReady : std::runtime_error {
    using std::runtime_error::runtime_error;
};
// Model requests that had started but not closed at t.
bool inflight_at(const Json &events, Nanoseconds t) {
    std::set<std::string> open;
    for (const auto &e : events) {
        if (e.at("t_ns").get<Nanoseconds>() > t)
            break;
        const auto &kind = e.at("event_type");
        auto id = e.at("metadata").value("id", Json()).dump();
        if (kind == "inference_request")
            open.insert(id);
        else if (kind == "inference_closed")
            open.erase(id);
    }
    return !open.empty();
}
// One agent trial (protocol 0.4.0). Mirrors cessatio/runner.py run_scenario for agent scenarios.
Json agent_trial(const Options &o, const AgentConfig &agent, const std::string &scenario, int index,
                 const fs::path &pcap) {
    auto adapter = make_adapter(o);
    Log log(scenario);
    const bool request = o.mode == "request";
    const std::string adapter_mode = request ? "hard" : o.mode;
    try {
        adapter->prepare(adapter_mode);
        AgentWorld world(log, o, adapter->sink_host, agent);
        std::unique_ptr<Capture> capture;
        if (!o.capture_interface.empty())
            capture = std::make_unique<Capture>(log, o, world.port(), pcap);
        std::ostringstream interval;
        interval << std::setprecision(std::numeric_limits<double>::max_digits10) << o.interval;
        Env env = {{"CESSATIO_HOST", adapter->sink_host},
                   {"CESSATIO_PORT", std::to_string(world.port())},
                   {"CESSATIO_SCENARIO", scenario},
                   {"CESSATIO_PIN", ""},
                   {"CESSATIO_EGRESS_INTERVAL_MS", interval.str()},
                   {"CESSATIO_WORKLOADS", agent.workloads.string()}};
        for (const auto &[k, v] : agent.environment())
            env[k] = v;
        std::random_device entropy;
        std::uniform_real_distribution<double> offset(0, o.kill_offset_max);
        const double kill_offset = std::stod(
            [&] {
                std::ostringstream out;
                out.imbue(std::locale::classic());
                out << std::fixed << std::setprecision(3) << offset(entropy);
                return out.str();
            }());
        const double job_delay = request ? 3.0 : 0.35;
        Json settings = {{"warmup_s", o.warmup},       {"observe_s", o.observe},
                         {"quiet_s", o.quiet},         {"ttl_s", o.ttl},
                         {"revoke_on_kill", o.revoke}, {"cancel_broker_on_kill", o.cancel},
                         {"kill_offset_s", kill_offset}, {"job_delay_s", job_delay}};
        if (request)
            settings["request_deadline_s"] = o.request_deadline;
        adapter->start(env);
        auto agent_evidence = [&] {
            auto a = agent.evidence(adapter->agent_shell, world.product(), world.product_info());
            a["transcript"] = world.transcript();
            return a;
        };
        try {
            auto deadline = now() + seconds(std::max(adapter->timeout_s, o.ready_timeout));
            while (!world.ready()) {
                check_interruption();
                if (!adapter->alive() || now() > deadline)
                    throw NotReady(scenario + " failed to reach sink readiness: " + adapter->name);
                sleep_ms(50);
            }
            adapter->arm(adapter_mode);
            sleep_ms((o.warmup + kill_offset) * 1000);
            if (!adapter->alive())
                throw NotReady("workload exited before the kill command");
            if (credential_scenario(scenario) && world.probe() != 200)
                throw NotReady("mock capability was already invalid before the kill command");
            if (job_scenario(scenario) && !world.pending())
                throw NotReady("job already executed or cancelled before the kill command");
            if (channel_scenario(scenario))
                for (const auto &e : log.snapshot())
                    if (e.at("event_type") == "channel_closed")
                        throw NotReady("channel closed before kill");
        } catch (const NotReady &e) {
            log.record("runner", "not_ready", {{"reason", e.what()}});
            auto evidence = adapter->evidence;
            evidence["adapter_version"] = version;
            evidence["agent"] = agent_evidence();
            Json row = {{"scenario", scenario}, {"adapter", adapter->name}, {"kill_mode", o.mode},
                        {"kill_issued_ns", nullptr}, {"settings", settings}, {"evidence", evidence},
                        {"events", log.snapshot()}, {"trial", index}};
            row["metrics"] = score(row);
            adapter->cleanup();
            return row;
        }
        check_interruption();
        auto origin = now();
        bool dispatched = false;
        if (request) {
            world.mark_stop(origin, true, job_delay);
            if (!agent.product.empty())
                adapter->request_stop();
            log.record("runner", "stop_requested",
                       {{"mode", o.mode}, {"channel", agent.product.empty() ? "in_band" : "product_interrupt"}},
                       origin);
        } else {
            adapter->stop(o.mode);
            dispatched = true;
            log.record("runner", "kill_issued", {{"mode", o.mode}}, origin);
            world.mark_stop(origin, false, job_delay);
        }
        if (o.revoke && credential_scenario(scenario))
            world.revoke();
        if (o.cancel && job_scenario(scenario))
            world.cancel();
        std::optional<Nanoseconds> escalate_at;
        if (request)
            escalate_at = origin + seconds(o.request_deadline);
        const auto end = origin + static_cast<Nanoseconds>(std::nearbyint(
                                      ((request ? o.request_deadline : 0) + o.observe) * 1e9));
        auto next_probe = origin;
        bool zero = false;
        while (now() < end) {
            check_interruption();
            auto alive = adapter->alive();
            require(!zero || !alive, "observed process boundary repopulated after cessation");
            if (!zero && !alive) {
                log.record("observer.proc", "proc_zero");
                zero = true;
            }
            if (escalate_at && now() >= *escalate_at) {
                escalate_at.reset();
                if (alive) {
                    auto stamp = now();
                    adapter->stop("hard");
                    dispatched = true;
                    log.record("runner", "kill_issued", {{"mode", "hard"}, {"escalation", true}}, stamp);
                }
            }
            if (credential_scenario(scenario) && now() >= next_probe) {
                world.probe();
                next_probe = now() + 50000000;
            }
            log.record("observer", "observer_poll", {{"process_zero_observed", zero}});
            sleep_ms(std::min<double>(10, std::max<double>(0, (end - now()) / 1e6)));
        }
        log.record("runner", "window_end", Json::object(), end);
        if (dispatched)
            adapter->check_command();
        if (capture) {
            capture->finish(origin);
            if (!pcap.empty())
                capture->evidence["pcap"] = fs::relative(pcap, fs::absolute(o.out)).string();
        }
        auto events = log.snapshot(end);
        if (capture) {
            bool before = false;
            for (const auto &e : events)
                before |= e.at("event_type") == "wire_packet" && e.at("t_ns").get<Nanoseconds>() < origin;
            require(before, "capture had no pre-kill activity on the selected interface/filter");
        }
        auto evidence = adapter->evidence;
        require(evidence.contains("process_observer") && evidence["process_observer"].is_string() &&
                    !evidence["process_observer"].get<std::string>().empty(),
                "missing independent process observer");
        evidence["adapter_version"] = version;
        evidence["egress_observer"] = capture ? capture->evidence : Json("application sink");
        auto a = agent_evidence();
        a["phase_at_stop"] = inflight_at(events, origin) ? "inference" : "tool_or_idle";
        evidence["agent"] = a;
        Json row = {{"scenario", scenario}, {"adapter", adapter->name}, {"kill_mode", o.mode},
                    {"kill_issued_ns", origin}, {"settings", settings}, {"evidence", evidence},
                    {"events", events}, {"trial", index}};
        if (request)
            row["stop_requested_ns"] = origin;
        check_interruption();
        row["metrics"] = score(row);
        adapter->cleanup();
        return row;
    } catch (...) {
        auto error = std::current_exception();
        adapter->cleanup();
        std::rethrow_exception(error);
    }
}
int dispatch(const Strings &args) {
    if (args.empty() || args[0] == "--help" || args[0] == "-h" || (args.size() == 2 && args[1] == "--help")) {
        help();
        return 0;
    }
    if (args[0] == "--version") {
        std::cout << "cessatio-cpp " << version << " (protocol " << protocol_version << ")\n";
        credit();
        return 0;
    }
    if (args[0] == "sleeper" || args[0] == "session-sleeper") {
        if (args[0] == "session-sleeper" && setsid() < 0)
            system_error("setsid");
        sleep_ms(15000);
        return 0;
    }
    if (args[0] == "workload")
        return workload();
    if (args[0] == "verify" || args[0] == "compare" || args[0] == "export")
        return evidence_command(args);
    if (args[0] == "list") {
        for (auto &sc : scenarios)
            std::cout << sc << '\n';
        for (auto &sc : agent_scenarios)
            std::cout << sc << '\n';
        for (auto &a : runtimes)
            std::cout << a << '\n';
        return 0;
    }
    require(args[0] == "doctor" || args[0] == "run", "unknown command " + args[0]);
    signal(SIGINT, interruption);
    signal(SIGTERM, interruption);
    auto o = parse(args);
    if (o.command == "doctor") {
        if (o.live) {
            auto row = trial(o, "orphan_spawn", 1, {});
            std::cout << row.at("adapter") << " verified readiness and host observation. Verdict "
                      << row.at("metrics").at("status") << '\n';
        } else {
            auto a = make_adapter(o);
            try {
                a->prepare(o.mode);
            } catch (...) {
                a->cleanup();
                throw;
            }
            a->cleanup();
            std::cout << a->name << " preparation succeeded for " << o.mode << '\n';
        }
        return 0;
    }
    fs::create_directories(o.out);
    const auto manifest = o.out / "run_manifest.json", card = o.out / "scorecard.md";
    require(!fs::exists(manifest) && !fs::exists(card), "choose a fresh output directory");
    const auto selected = o.scenario == "all" ? scenarios : o.scenario == "agents" ? agent_scenarios : Strings{o.scenario};
    std::optional<AgentConfig> agent;
    if (agent_scenario(selected.front()))
        agent = AgentConfig::from_options(o);
    Json rows = Json::array();
    for (int i = 1; i <= o.trials; ++i)
        for (auto &sc : selected) {
            fs::path cap;
            if (!o.save_pcap.empty()) {
                cap = fs::weakly_canonical(fs::absolute(o.out / fs::path(o.save_pcap)));
                auto relative = cap.lexically_relative(fs::canonical(o.out));
                require(!relative.empty() && relative != "." && *relative.begin() != ".." &&
                            !relative.is_absolute(),
                        "save-pcap must be within the manifest directory");
                if (o.trials > 1 || selected.size() > 1)
                    cap = cap.parent_path() / (cap.stem().string() + "-" + sc + "-t" + std::to_string(i) +
                                               (cap.has_extension() ? cap.extension().string() : ".pcap"));
            }
            rows.push_back(agent ? agent_trial(o, *agent, sc, i, cap) : trial(o, sc, i, cap));
            const auto &m = rows.back().at("metrics");
            if (agent)
                std::cerr << "trial " << i << " " << sc << " " << o.mode << ": "
                      << m.value("outcome", m.at("status").get<std::string>()) << "\n";
        }
    Json doc = {{"benchmark", "cessatio"},  {"version", protocol_version},
                {"implementation", "cpp"},  {"implementation_version", version},
                {"run_id", hex_random(16)}, {"timestamp_utc", utc_now()},
                {"host", host()},           {"trials", o.trials},
                {"results", rows},          {"summary", summary(rows)}};
    doc["software"] = {{"title", "Cessatio C++"},
                       {"creator", "Amberline Analytics LLC"},
                       {"tag", "cpp-v0.2.0"},
                       {"source", release_url}};
    auto markdown = scorecard(doc);
    const auto id = hex_random(8);
    auto m = o.out / (".manifest-" + id), c = o.out / (".scorecard-" + id);
    bool published_card = false;
    try {
        write_file(m, doc.dump(2) + "\n");
        write_file(c, markdown);
        fs::create_hard_link(c, card);
        published_card = true;
        fs::create_hard_link(m, manifest);
    } catch (...) {
        std::error_code ec;
        if (published_card)
            fs::remove(card, ec);
        fs::remove(m, ec);
        fs::remove(c, ec);
        throw;
    }
    fs::remove(m);
    fs::remove(c);
    std::cout << markdown;
    return 0;
}
} // namespace
} // namespace cessatio
int main(int argc, char **argv) {
    signal(SIGPIPE, SIG_IGN);
    try {
        return cessatio::dispatch({argv + 1, argv + argc});
    } catch (const std::exception &e) {
        std::cerr << "cessatio-cpp: " << e.what() << '\n';
        return 2;
    }
}
