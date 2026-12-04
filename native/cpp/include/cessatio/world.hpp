#pragma once
#include "core.hpp"
#include <memory>
namespace cessatio {
class World {
    struct State;
    std::unique_ptr<State> state_;

  public:
    World(Log &log, const Options &options, const std::string &host);
    ~World();
    bool ready();
    int port() const;
    std::string pin() const;
    int probe();
    void revoke();
    void cancel();
    bool pending();
    void check();
};
int workload();
} // namespace cessatio
