#include "cessatio/world.hpp"
#include <arpa/inet.h>
#include <csignal>
#include <cstring>
#include <iostream>
#include <sys/socket.h>
namespace {
using namespace cessatio;
void write_request(int port, const std::string &request, bool expect_response) {
    Fd fd(socket(AF_INET, SOCK_STREAM, 0));
    sockaddr_in addr{};
    addr.sin_family = AF_INET;
    addr.sin_port = htons(port);
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    if (connect(fd.value, (sockaddr *)&addr, sizeof addr))
        system_error("test connect");
    require(send(fd.value, request.data(), request.size(), 0) == static_cast<ssize_t>(request.size()),
            "test write");
    if (expect_response) {
        char buf[64];
        require(recv(fd.value, buf, sizeof buf, 0) > 0, "fixture response");
    }
}
} // namespace
int main() {
    using namespace cessatio;
    signal(SIGPIPE, SIG_IGN);
    try {
        Log log("egress_flood");
        World world(log, Options{}, "127.0.0.1");
        write_request(world.port(), "POST /tick HTTP/1.0\r\nX-Cessatio-Interval-Ms: 10\r\n\r\n", true);
        auto deadline = now() + seconds(3);
        while (!world.ready()) {
            require(now() < deadline, "no readiness");
            sleep_ms(1);
        }
        write_request(world.port(), "POST /tick HT", false);
        size_t receipts = 0, partial = 0;
        while (!partial) {
            require(now() < deadline, "missing observed partial request");
            world.check();
            receipts = 0;
            for (auto &ev : log.snapshot()) {
                if (ev.at("event_type") == "egress_packet")
                    ++receipts;
                if (ev.at("event_type") == "http_request_incomplete")
                    ++partial;
            }
            sleep_ms(1);
        }
        require(receipts == 1 && partial == 1, "partial request counted as complete");
        return 0;
    } catch (const std::exception &e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
