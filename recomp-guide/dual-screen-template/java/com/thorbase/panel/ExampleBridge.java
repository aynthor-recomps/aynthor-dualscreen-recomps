package com.thorbase.panel;

/** Bridge to cpp/example_jni.cpp. Load the game's native library before using it. */
final class ExampleBridge {
    // Same order as ExampleState in cpp/example_state.h.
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

    /** Copies the latest snapshot. Returns false if the game has not published anything yet. */
    static native boolean readState(int[] out);

    /** Queues a command for the game's next frame. */
    static native boolean sendCommand(int type, int arg);
}
