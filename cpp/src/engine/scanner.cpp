#include "scanner.h"
#include "utils.h"

#include <chrono>
#include <cstring>

#include <sys/socket.h>
#include <arpa/inet.h>
#include <unistd.h>
#include <fcntl.h>
#include <poll.h>
#include <errno.h>

namespace cerberus::core {

    class ScopedSocket {
    public:
        ScopedSocket(int domain, int type, int protocol) {
            fd_ = ::socket(domain, type, protocol);
        }
        ~ScopedSocket() {
            if (fd_ >= 0) ::close(fd_);
        }
        
        int get() const { return fd_; }
        bool is_valid() const { return fd_ >= 0; }
        
        ScopedSocket(const ScopedSocket&) = delete;
        ScopedSocket& operator=(const ScopedSocket&) = delete;
        
    private:
        int fd_;
    };

    PortResult TCPScanner::probe(const std::string& ip, int port, int timeout_ms) const {
        PortResult result;
        result.port = port;
        result.is_open = false;
        result.latency_ms = 0.0;
        
        auto start_time = std::chrono::high_resolution_clock::now();

        ScopedSocket sock(AF_INET, SOCK_STREAM, 0);
        if (!sock.is_valid()) return result;

        struct sockaddr_in addr;
        std::memset(&addr, 0, sizeof(addr));
        addr.sin_family = AF_INET;
        addr.sin_port = htons(port);
        
        if (inet_pton(AF_INET, ip.c_str(), &addr.sin_addr) <= 0) {
            return result;
        }

        int flags = fcntl(sock.get(), F_GETFL, 0);
        if (flags == -1) return result;
        fcntl(sock.get(), F_SETFL, flags | O_NONBLOCK);
        int res = connect(sock.get(), (struct sockaddr*)&addr, sizeof(addr));
        bool connected = false;

        if (res < 0) {
            if (errno == EINPROGRESS) {
                struct pollfd pfd;
                pfd.fd = sock.get();
                pfd.events = POLLOUT;
                
                int poll_res = poll(&pfd, 1, timeout_ms);
                if (poll_res > 0) {
                    int so_error = 0;
                    socklen_t len = sizeof(so_error);
                    if (getsockopt(sock.get(), SOL_SOCKET, SO_ERROR, &so_error, &len) == 0) {
                        if (so_error == 0) connected = true;
                    }
                }
            }
        } else {
            connected = true;
        }

        if (connected) {
            result.is_open = true;
            auto end_time = std::chrono::high_resolution_clock::now();
            std::chrono::duration<double, std::milli> latency = end_time - start_time;
            result.latency_ms = latency.count();

            struct pollfd pfd_read;
            pfd_read.fd = sock.get();
            pfd_read.events = POLLIN;

            int read_timeout = (timeout_ms > 500) ? 500 : timeout_ms;
            int poll_read = poll(&pfd_read, 1, read_timeout);

            if (poll_read > 0 && (pfd_read.revents & POLLIN)) {
                char buffer[512];
                std::memset(buffer, 0, sizeof(buffer));
                ssize_t bytes_read = recv(sock.get(), buffer, sizeof(buffer) - 1, 0);
                if (bytes_read > 0) {
                    result.banner = cerberus::utils::sanitize_banner(std::string(buffer));
                }
            }
        }
        return result;
    }

}