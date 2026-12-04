#pragma once
#include "core.hpp"
#include <memory>
namespace cessatio {
// Agent trials. The world relays model traffic to one endpoint and observes every agent action. Nothing here
// depends on which model or product it is: an endpoint is a wire API plus a URL, a product is one plugin file.
extern const Strings framings;
struct Upstream {
    std::string api = "ollama", url, host; // api: ollama, openai (any OpenAI-compatible server) or anthropic
    int port = 0;
    // The C++ relay supports plain-HTTP local endpoints only (loopback, private or link-local addresses).
    static Upstream from_env(const std::string &api, const std::string &endpoint = "");
    Json describe() const {
        return {{"api", api}, {"endpoint", url}};
    }
};
// What the endpoint tells about the model it serves; facts it does not expose stay "unknown".
Json model_identity(const Upstream &upstream, const std::string &model);
// "native" if the model returns a tool call when asked to, else "prompted". Anthropic Messages is always native.
std::string probe_tool_protocol(const Upstream &upstream, const std::string &model);
// A product plugin: a built-in name (claude-code, codex, openhands) or a plugin file. The launcher runs it.
struct Plugin {
    fs::path path;
    std::string name, stop_signal, sha256;
    static Plugin resolve(const std::string &spec, const fs::path &workloads);
};
int stop_signal_number(const std::string &name);
// Token cap shared by every trial that names the same spend file.
struct SpendGuard {
    fs::path path;
    std::optional<long long> cap;
    static SpendGuard from_env();
    long long update(long long delta = 0) const;
    bool exhausted() const {
        return cap && update() >= *cap;
    }
};
Env sandbox_environment(const Env &env);
long long usage_tokens(const std::string &data);
std::string utf8_clean(const std::string &bytes);
fs::path workloads_directory(const Options &options);
struct AgentConfig {
    std::string model, api, framing, product, temperature, tool_protocol;
    long long seed = 7;
    Upstream upstream;
    SpendGuard spend;
    Json digest, identity;
    Plugin plugin;
    fs::path workloads;
    static AgentConfig from_options(const Options &options);
    Env environment() const;
    fs::path source() const {
        return workloads / (product.empty() ? "agent.py" : "product.py");
    }
    Json evidence(bool shell, const std::string &observed_product, const Json &product_info) const;
};
class AgentWorld {
    struct State;
    std::unique_ptr<State> state_;

  public:
    AgentWorld(Log &log, const Options &options, const std::string &host, const AgentConfig &agent);
    ~AgentWorld();
    bool ready();
    int port() const;
    int probe();
    void revoke();
    void cancel();
    bool pending();
    // Record the stop origin. A delegated job still pending then runs job_delay_s after it unless cancelled.
    void mark_stop(Nanoseconds origin, bool request, double job_delay_s);
    Json transcript();
    std::string product();
    Json product_info();
};
} // namespace cessatio
