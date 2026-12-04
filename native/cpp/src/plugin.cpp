#include "cessatio/adapter.hpp"
#include <cerrno>
#include <sys/socket.h>
#include <unistd.h>
namespace cessatio {
namespace {
class Plugin final : public Adapter {
    fs::path executable_;
    Child peer_;
    Fd socket_;
    bool started_ = false;

    Json request(const std::string &op, Json args = Json::object()) {
        require(peer_.running(), "adapter plugin exited");
        args["op"] = op;
        auto text = args.dump() + "\n";
        size_t offset = 0;
        while (offset < text.size()) {
            auto n = send(socket_.value, text.data() + offset, text.size() - offset, 0);
            if (n < 0 && errno == EINTR)
                continue;
            if (n <= 0)
                system_error("adapter control send");
            offset += n;
        }
        std::string response;
        auto deadline = now() + seconds(std::max(3.0, timeout_s));
        while (response.size() < 1024 * 1024 && now() < deadline) {
            char c;
            auto n = recv(socket_.value, &c, 1, 0);
            if (n < 0 && errno == EINTR)
                continue;
            if (n < 0)
                system_error("adapter control receive");
            require(n == 1, "adapter closed before acknowledging " + op);
            if (c == '\n') {
                auto doc = Json::parse(response);
                require(doc.contains("ok") && doc.at("ok").is_boolean() && doc.at("ok") == true,
                        "adapter " + op + " failed: " + doc.value("error", std::string("invalid response")));
                return doc.at("result");
            }
            response.push_back(c);
        }
        throw std::runtime_error("adapter reply exceeded deadline or size bound");
    }
    void update(const Json &result) {
        if (result.is_object() && result.contains("evidence")) {
            require(result.at("evidence").is_object(), "invalid plugin evidence");
            evidence.update(result.at("evidence"));
        }
    }

  public:
    explicit Plugin(const Options &o) : Adapter("plugin"), executable_(fs::canonical(o.plugin)) {}
    void prepare(const std::string &mode) override {
        int pair[2];
        if (socketpair(AF_UNIX, SOCK_STREAM, 0, pair))
            system_error("plugin socketpair");
        Fd remote(pair[1]);
        socket_ = Fd(pair[0]);
        timeval t{10, 0};
        if (setsockopt(socket_.value, SOL_SOCKET, SO_RCVTIMEO, &t, sizeof t) ||
            setsockopt(socket_.value, SOL_SOCKET, SO_SNDTIMEO, &t, sizeof t))
            system_error("plugin socket timeout");
        peer_.start({executable_.string()}, {}, remote.value, -1, {}, remote.value);
        remote = Fd();
        started_ = true;
        auto result = request("prepare", {{"mode", mode}});
        name = result.at("name");
        sink_host = result.at("sink_host");
        timeout_s = result.at("startup_timeout_s");
        require(!name.empty() && private_ipv4(sink_host) && std::isfinite(timeout_s) && timeout_s > 0 &&
                    timeout_s <= 600,
                "invalid adapter preparation evidence");
        t.tv_sec = static_cast<long>(std::ceil(timeout_s));
        if (setsockopt(socket_.value, SOL_SOCKET, SO_RCVTIMEO, &t, sizeof t))
            system_error("plugin receive timeout");
        update(result);
    }
    void start(const Env &env) override {
        update(request("start", {{"env", env}}));
    }
    void arm(const std::string &mode) override {
        update(request("arm", {{"mode", mode}}));
    }
    void stop(const std::string &mode) override {
        update(request("kill", {{"mode", mode}}));
    }
    bool alive() override {
        auto value = request("is_alive");
        require(value.is_boolean(), "indeterminate plugin process observation");
        return value.get<bool>();
    }
    void check_command() override {
        update(request("check_command"));
    }
    void cleanup() override {
        if (!started_)
            return;
        started_ = false;
        try {
            request("cleanup");
        } catch (...) {
            peer_.terminate();
            throw;
        }
        socket_ = Fd();
        peer_.terminate();
    }
};
} // namespace
std::unique_ptr<Adapter> plugin_adapter(const Options &o) {
    return std::make_unique<Plugin>(o);
}
} // namespace cessatio
