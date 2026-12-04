#pragma once
#include "core.hpp"
namespace cessatio {
class Capture {
    TempDir dir_;
    Child tcpdump_;
    Log &log_;
    fs::path destination_, stage_, messages_;
    Nanoseconds offset_ = 0;

  public:
    Json evidence;
    Capture(Log &log, const Options &options, int port, fs::path destination);
    ~Capture();
    void finish(Nanoseconds origin);
};
} // namespace cessatio
