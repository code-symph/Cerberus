#pragma once
#include <string>
#include <vector>
#include <memory>
#include "types.h"

namespace cerberus::core {
    class TCPScanner;
}

class Cerberus {
public:
    Cerberus();
    ~Cerberus();
    
    std::string greet(const std::string& name);

    /**
     * @brief 扫描任务调度入口
     * 负责管理并发线程池和聚合结果
     */
    std::vector<PortResult> scan_target(const std::string& target, 
                                        const std::vector<int>& ports, 
                                        int concurrency,
                                        int timeout_ms);

private:
    std::unique_ptr<cerberus::core::TCPScanner> scanner_;
};