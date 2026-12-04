#include <iostream>
#include <nlohmann/json.hpp>
int main() {
    using Json = nlohmann::json;
    std::string line;
    while (std::getline(std::cin, line)) {
        auto req = Json::parse(line);
        const auto &op = req.at("op");
        Json result = Json::object();
        if (op == "prepare")
            result = {{"name", "indeterminate"}, {"sink_host", "127.0.0.1"}, {"startup_timeout_s", 1}};
        if (op == "is_alive")
            result = nullptr;
        std::cout << Json{{"ok", true}, {"result", result}}.dump() << std::endl;
        if (op == "cleanup")
            break;
    }
}
