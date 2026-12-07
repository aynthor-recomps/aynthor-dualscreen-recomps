#include <jni.h>
#include <cstring>
#include "example_state.h"

extern "C" JNIEXPORT jboolean JNICALL
Java_com_thorbase_panel_ExampleBridge_readState(JNIEnv* env, jclass, jintArray out) {
    constexpr jsize kFields = sizeof(ExampleState) / sizeof(jint);
    const auto state = g_state.read();
    if (!state || !out || env->GetArrayLength(out) < kFields) return JNI_FALSE;
    jint raw[kFields];
    std::memcpy(raw, &*state, sizeof(raw));
    env->SetIntArrayRegion(out, 0, kFields, raw);
    return JNI_TRUE;
}

extern "C" JNIEXPORT jboolean JNICALL
Java_com_thorbase_panel_ExampleBridge_sendCommand(JNIEnv*, jclass, jint type, jint arg) {
    return g_commands.push({type, arg}) ? JNI_TRUE : JNI_FALSE;
}
