// Example state and commands. Copy and adapt for each game.
#pragma once
#include "thor_panel.h"

// int32_t only, in the same order as ExampleBridge.java.
struct ExampleState {
    int32_t magic = 0x54484F52;  // "THOR"
    int32_t version = 1;         // increase when the fields change
    int32_t in_game = 0;         // 0 on the title screen and in videos
    int32_t health = 0;
    int32_t max_health = 0;
    int32_t coins = 0;
    int32_t room = 0;
};
static_assert(sizeof(ExampleState) == 7 * sizeof(int32_t));

struct ExampleCommand {
    int32_t type;
    int32_t arg;
};

inline thor::Snapshot<ExampleState> g_state;
inline thor::CommandQueue<ExampleCommand, 32> g_commands;
