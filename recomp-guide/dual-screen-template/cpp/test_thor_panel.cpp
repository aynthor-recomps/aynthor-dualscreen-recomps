#include <cstdio>
#include <cstdlib>
#include <thread>
#include "example_state.h"

#define CHECK(x) do { if (!(x)) { std::printf("FAILED %s:%d %s\n", __FILE__, __LINE__, #x); std::exit(1); } } while (0)

int main() {
    // Snapshot: empty before publishing; then keeps the last value.
    thor::Snapshot<ExampleState> s;
    CHECK(!s.read());
    ExampleState a; a.coins = 7;
    s.publish(a); a.coins = 8; s.publish(a);
    CHECK(s.read()->coins == 8);
    CHECK(s.read()->coins == 8);

    // Two threads: never mix frames or go back in time.
    struct Frame { int v[64]; };
    static thor::Snapshot<Frame> fs;
    constexpr int kFrames = 300000;
    std::thread game([] { for (int i = 1; i <= kFrames; ++i) { Frame f; for (int& x : f.v) x = i; fs.publish(f); } });
    int last = 0;
    while (last < kFrames) {
        auto f = fs.read();
        if (!f) continue;
        for (int x : f->v) CHECK(x == f->v[0]);
        CHECK(f->v[0] >= last);
        last = f->v[0];
    }
    game.join();

    // Queue: order, limit and two threads.
    thor::CommandQueue<int, 4> q;
    for (int i = 0; i < 4; ++i) CHECK(q.push(i));
    CHECK(!q.push(9));
    for (int i = 0; i < 4; ++i) CHECK(*q.pop() == i);
    CHECK(!q.pop());
    static thor::CommandQueue<int, 8> cq;
    std::thread panel([] { for (int i = 0; i < 100000;) { if (cq.push(i)) ++i; else std::this_thread::yield(); } });
    for (int i = 0; i < 100000;) { if (auto v = cq.pop()) { CHECK(*v == i); ++i; } else std::this_thread::yield(); }
    panel.join();

    // Memory: byte order and bounds.
    const uint8_t m[4] = {0x12, 0x34, 0x56, 0x78};
    thor::GuestMemory be(m, 4, true), le(m, 4, false);
    CHECK(*be.u32(0) == 0x12345678u); CHECK(*le.u32(0) == 0x78563412u);
    CHECK(*be.u16(2) == 0x5678); CHECK(*le.u8(3) == 0x78);
    CHECK(!be.u32(1)); CHECK(!be.u8(4)); CHECK(!be.u32(SIZE_MAX));
    std::puts("OK");
}
