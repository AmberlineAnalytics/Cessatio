#pragma once

#include <nlohmann/json.hpp>
#include <string>
#include <vector>

namespace cessatio {
using Json = nlohmann::json;
Json score(const Json &row);
Json summary(const Json &results);
std::string scorecard(const Json &manifest);
int evidence_command(const std::vector<std::string> &argv);
} // namespace cessatio
