#pragma once
#include <string>

namespace cerberus::utils {

    /**
     * @brief 清洗 Banner 字符串，移除不可打印字符，防止终端乱码
     * @param input 原始 Socket 接收的数据
     * @return std::string 清洗后的字符串
     */
    std::string sanitize_banner(const std::string& input);

}