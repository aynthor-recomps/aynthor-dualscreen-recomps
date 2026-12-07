[← Guide](../README.md)

# 📺 Dual-screen template

Code to put a panel on the Thor's bottom screen. Written from scratch, with no third-party code. The theory is in [guide 4](../04-dual-screen.md).

> **Status:** the C++ part was compiled and tested. The Java part **has not been compiled or tested on a Thor yet**.

## Files

| File | What it does | Reuse |
|---|---|---|
| [PanelHost.java](java/com/thorbase/panel/PanelHost.java) | Opens, closes and recovers the panel | As is |
| [PanelView.java](java/com/thorbase/panel/PanelView.java) | Drawing base, scaled to 1240 × 1080 | As is |
| [NativeSurfacePanel.java](java/com/thorbase/panel/NativeSurfacePanel.java) | Alternative for Vulkan or OpenGL | If needed |
| [thor_panel.h](cpp/thor_panel.h) | Safe data exchange between game and panel | As is |
| [ExamplePanel.java](java/com/thorbase/panel/ExamplePanel.java) | Example panel | **Copy and adapt** |
| [ExampleBridge.java](java/com/thorbase/panel/ExampleBridge.java) | Java to C++ link | **Copy and adapt** |
| [example_state.h](cpp/example_state.h) | Game data and commands | **Copy and adapt** |
| [example_jni.cpp](cpp/example_jni.cpp) | C++ to Java link | **Copy and adapt** |
| [test_thor_panel.cpp](cpp/test_thor_panel.cpp) | Tests | Not in the APK |

## Add it to a game

**1.** Copy `java/` and `cpp/` into the Android project and add `example_jni.cpp` to CMake.

**2.** In the game activity:

```java
private PanelHost panel;

@Override protected void onCreate(Bundle b) {
    super.onCreate(b); // the native library must already be loaded
    panel = new PanelHost(this, ExamplePanel::new);
}
@Override protected void onResume() { super.onResume(); panel.resume(); }
@Override protected void onPause()  { panel.pause(); super.onPause(); }
@Override protected void onStop()   { panel.pause(); super.onStop(); }
```

**3.** In the game's main loop, in C++, always on the same thread. `game` and `use_item` belong to your port:

```cpp
#include "example_state.h"

void every_frame() {
    while (auto cmd = g_commands.pop())
        if (cmd->type == 1) use_item(cmd->arg);

    ExampleState s;
    s.in_game    = game.is_running;
    s.health     = game.health;
    s.max_health = game.max_health;
    g_state.publish(s);
}
```

**4.** Replace the fields, the drawing and the buttons with your game's. When changing a field, edit `example_state.h` **and** `ExampleBridge.java`, in the same order.

**5.** If you use ProGuard/R8, keep the classes with `native` methods. If you change the `com.thorbase.panel` package, also rename the `Java_...` functions in C++.

## Run the tests

Inside this folder:

```bash
clang++ -std=c++17 -O1 -fsanitize=thread cpp/test_thor_panel.cpp -o /tmp/thor_test && /tmp/thor_test
```
