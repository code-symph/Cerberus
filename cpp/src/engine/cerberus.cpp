#include "cerberus.h"
#include "scanner.h"

#include <thread>
#include <atomic>
#include <algorithm>
#include <mutex>

Cerberus::Cerberus() : scanner_(std::make_unique<cerberus::core::TCPScanner>()) {}

Cerberus::~Cerberus() = default;

std::string Cerberus::greet(const std::string& name)
{
    return "你好, " + name + " 来自 C++ 核心";
}

std::vector<PortResult> Cerberus::scan_target(const std::string& target, 
                                              const std::vector<int>& ports, 
                                              int concurrency,
                                              int timeout_ms) 
{
    std::vector<PortResult> results;
    std::mutex result_mutex;
    std::atomic<size_t> current_idx(0);
    std::vector<std::thread> threads;

    if (ports.empty()) return results;

    auto worker = [&]() {
        while (true) {
            size_t idx = current_idx.fetch_add(1);
            if (idx >= ports.size()) break;

            int port = ports[idx];
            
            PortResult res = scanner_->probe(target, port, timeout_ms);
            
            if (res.is_open) {
                std::lock_guard<std::mutex> lock(result_mutex);
                results.push_back(res);
            }
        }
    };

    int num_threads = std::min((size_t)concurrency, ports.size());
    if (num_threads < 1) num_threads = 1;

    threads.reserve(num_threads);
    for (int i = 0; i < num_threads; ++i) {
        threads.emplace_back(worker);
    }

    for (auto& t : threads) {
        if (t.joinable()) t.join();
    }

    std::sort(results.begin(), results.end(), [](const PortResult& a, const PortResult& b) {
        return a.port < b.port;
    });
    
    return results;
}