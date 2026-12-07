// Exemplo de estado e comandos. Copie e adapte para cada jogo.
#pragma once
#include "thor_panel.h"

// Só int32_t, na mesma ordem de ExampleBridge.java.
struct ExampleState {
    int32_t magic = 0x54484F52;  // "THOR"
    int32_t version = 1;         // aumente ao mudar os campos
    int32_t in_game = 0;         // 0 no título e em vídeos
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
