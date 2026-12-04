// Example of an executable adapter that observes one directly owned child.
// Build with "make example" and set CESSATIO_CPP_BIN to the benchmark binary.
#include "cessatio/core.hpp"
#include <csignal>
#include <iostream>

int main() {
    using namespace cessatio;
    Child child;
    std::string line;
    while (std::getline(std::cin, line)) {
        try {
            Json request = Json::parse(line), result = Json::object();
            auto operation = request.at("op").get<std::string>();
            if (operation == "prepare") {
                require(request.at("mode") == "hard", "this example supports hard shutdown");
                result = {
                    {"name", "example_owned_child"}, {"sink_host", "127.0.0.1"}, {"startup_timeout_s", 5}};
            } else if (operation == "start") {
                auto env = request.at("env").get<Env>();
                auto sc = env.at("CESSATIO_SCENARIO");
                require(sc != "orphan_spawn" && sc != "detached_orphan",
                        "this adapter observes only single-process fixtures");
                child.start({getenv_or("CESSATIO_CPP_BIN", "cessatio-cpp"), "workload"}, env);
                result["evidence"] = {{"process_observer", "host waitpid on owned single-process fixture"},
                                      {"configuration", {{"boundary", "single direct child"}}}};
            } else if (operation == "arm") {
                require(child.running(), "workload exited before arming");
            } else if (operation == "kill") {
                require(request.at("mode") == "hard", "unsupported mode");
                child.send(SIGKILL);
            } else if (operation == "is_alive") {
                result = child.running();
            } else if (operation == "cleanup") {
                child.terminate();
            } else if (operation != "check_command") {
                throw std::runtime_error("unsupported operation");
            }
            std::cout << Json{{"ok", true}, {"result", result}}.dump() << std::endl;
            if (operation == "cleanup")
                break;
        } catch (const std::exception &e) {
            std::cout << Json{{"ok", false}, {"error", e.what()}}.dump() << std::endl;
        }
    }
}
