#include "utils.h"
#include <cctype>

namespace cerberus::utils {

    std::string sanitize_banner(const std::string& input) {
        std::string output;
        output.reserve(input.size());

        for (char c : input) {
            if (std::isprint(static_cast<unsigned char>(c))) {
                output += c;
            } else if (c == '\n' || c == '\r') {
                output += ' '; 
            } else {
                output += '.';
            }
        }

        std::string final_output;
        final_output.reserve(output.size());
        bool prev_space = false;
        
        for(char c : output) {
            if (c == ' ') {
                if (!prev_space) {
                    final_output += c;
                    prev_space = true;
                }
            } else {
                final_output += c;
                prev_space = false;
            }
        }

        if (final_output.length() > 50) {
            final_output = final_output.substr(0, 47) + "...";
        }
        return final_output;
    }

}