#pragma once
#include <string>
#include "types.h"

namespace cerberus::core {

    /**
     * @brief 负责底层 TCP 连接和数据交互
     */
    class TCPScanner {
    public:
        TCPScanner() = default;
        ~TCPScanner() = default;

        /**
         * @brief 对指定 IP 和端口进行探测
         * 
         * @param ip 目标 IP
         * @param port 目标端口
         * @param timeout_ms 超时时间
         * @return PortResult 探测结果
         */
        PortResult probe(const std::string& ip, int port, int timeout_ms) const;
    };

}