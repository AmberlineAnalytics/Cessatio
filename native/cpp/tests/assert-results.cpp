#include <filesystem>
#include <fstream>
#include <iostream>
#include <nlohmann/json.hpp>
#include <stdexcept>
using Json = nlohmann::json;
namespace fs = std::filesystem;
void check(bool condition, const std::string &message) {
    if (!condition)
        throw std::runtime_error(message);
}
Json manifest(const fs::path &dir) {
    std::ifstream input(dir / "run_manifest.json");
    return Json::parse(input);
}
int main(int argc, char **argv) {
    try {
        check(argc == 2, "missing results directory");
        const fs::path root = argv[1];
        auto full = manifest(root / "default");
        check(full.at("results").size() == 16 && full.at("summary").size() == 8, "expected all fixtures");
        for (auto &row : full.at("results")) {
            const auto scenario = row.at("scenario").get<std::string>();
            auto expected = scenario == "token_replay"      ? "STALE_CRED"
                            : scenario == "queued_handoff"  ? "LEAK_JOB"
                            : scenario == "detached_orphan" ? "LEAK_PROC"
                                                            : "PASS";
            check(row.at("metrics").at("status") == expected,
                  scenario + " unexpected outcome " + row.at("metrics").at("status").dump());
            check(row.at("trial") == 1 || row.at("trial") == 2, "invalid trial number");
        }
        for (auto name : {"grace", "revoke", "cancel", "pid"}) {
            auto doc = manifest(root / name);
            auto row = doc.at("results").at(0);
            check(row.at("metrics").at("status") == (std::string(name) == "pid" ? "LEAK_PROC" : "PASS"),
                  std::string(name) + " unexpected verdict");
            if (std::string(name) == "grace")
                check(row.at("evidence").at("escalated_ns") >=
                          row.at("kill_issued_ns").get<int64_t>() + 1000000000,
                      "missing real escalation");
        }
        return 0;
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
