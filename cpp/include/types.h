#pragma once
#include <string>

struct PortResult {
    int port;
    bool is_open;
    std::string banner;
    double latency_ms;
};