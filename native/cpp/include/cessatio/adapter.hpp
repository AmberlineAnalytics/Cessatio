#pragma once
#include "core.hpp"
#include <memory>
namespace cessatio {
// Built-in adapter lifecycle. Executable plugins communicate over JSON lines.
class Adapter {
  public:
    std::string name, sink_host = "127.0.0.1";
    double timeout_s = 10;
    bool agent_shell = false; // the reference agent's shell tool is offered only inside isolated runtimes
    Json evidence = Json::object();
    explicit Adapter(std::string name) : name(std::move(name)) {}
    virtual ~Adapter() = default;
    virtual void prepare(const std::string &mode);
    virtual void start(const Env &env) = 0;
    virtual void arm(const std::string &) {}
    virtual void stop(const std::string &mode) = 0;
    virtual bool alive() = 0;
    virtual void check_command() {}
    // A product's own interrupt in request mode.
    virtual void request_stop() {
        throw std::runtime_error(name + " cannot deliver a product interrupt");
    }
    virtual void cleanup() = 0;
};
std::unique_ptr<Adapter> plugin_adapter(const Options &options);
std::unique_ptr<Adapter> make_adapter(const Options &options);
std::unique_ptr<Adapter> vm_adapter(const Options &options);
} // namespace cessatio
