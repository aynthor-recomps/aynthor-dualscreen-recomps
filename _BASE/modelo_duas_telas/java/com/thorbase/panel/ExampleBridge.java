package com.thorbase.panel;

/** Ponte com cpp/example_jni.cpp. Carregue a biblioteca nativa do jogo antes de usar. */
final class ExampleBridge {
    // Mesma ordem de ExampleState em cpp/example_state.h.
    static final int MAGIC = 0;
    static final int VERSION = 1;
    static final int IN_GAME = 2;
    static final int HEALTH = 3;
    static final int MAX_HEALTH = 4;
    static final int COINS = 5;
    static final int ROOM = 6;
    static final int FIELDS = 7;

    static final int MAGIC_VALUE = 0x54484F52; // "THOR"
    static final int VERSION_VALUE = 1;

    static final int CMD_USE_ITEM = 1;

    private ExampleBridge() {
    }

    /** Copia a foto mais recente. Devolve false se o jogo ainda não publicou nada. */
    static native boolean readState(int[] out);

    /** Enfileira um comando para o próximo quadro do jogo. */
    static native boolean sendCommand(int type, int arg);
}
