[← Guide](README.md)

# 10. Thor field notes

What we measured and learned on a real AYN Thor while making [Dragon Ball Z](https://github.com/aynthor-recomps/dragon-ball-z-infinite-world). Use it with [Thor hardware](01-thor-hardware.md).

## The four models

| Model | Chip | GPU | RAM | Port target |
|:--|:--|:--|:--|:--|
| **Lite** | Snapdragon 865 | Adreno 650 | 8 GB LPDDR4X | **The floor: everything must run here** |
| **Thor** (base) | Snapdragon 8 Gen 2 | Adreno 740 | 8 GB | The one we test on |
| **Pro** | Snapdragon 8 Gen 2 | Adreno 740 | 12 GB | Same speed as the base |
| **Max** | Snapdragon 8 Gen 2 | Adreno 740 | 16 GB | Same speed as the base |

The screens are the same on all of them: **1920 × 1080** on top and **1240 × 1080** on the bottom.

The Lite's CPU and GPU are about **half as fast** as the 8 Gen 2. Rules that follow from it:

1. **Budget for the Lite.** On the 8 Gen 2, a port should use at most half of each frame (8 ms of the 16.7 ms at 60 fps) on any one thread, and the GPU should never make the game wait.
2. **Memory is never the problem; the GPU can be.** Keep textures and render targets small enough for 8 GB shared with Android.
3. **Give the player a way out.** A resolution setting (100 / 90 / 80 / 70% of the screen) costs little and saves a slow device. DBZ reads it once at start.
4. **Decide at run time, never by model name.** Read `GL_RENDERER` (`Adreno (TM) 650` or `740`) or measure the first seconds, and pick lighter defaults on a slow GPU.
5. **Write down the model** in every test result.

What DBZ measured on the base Thor, in a fight at 1080p and 60 fps: the game's thread at about **5%**, the PS2's vector unit at **3.4 ms** per picture, the render thread at **5%**, **0%** waiting for the GPU, and under **40 MB** of textures. That leaves room for the Lite.

## Screen sizes for each console

Integer scales look sharpest. When the integer scale leaves too much empty space, fill the height and accept a fractional scale.

| Console | Native | Top (1920 × 1080) | Bottom (1240 × 1080) |
|:--|:--|:--|:--|
| Game Boy / Color | 160 × 144 | 7× → 1120 × 1008 | 7× → 1120 × 1008 |
| Game Boy Advance | 240 × 160 | 6× → 1440 × 960 | 5× → 1200 × 800 |
| Nintendo DS (each screen) | 256 × 192 | 5× → 1280 × 960 | 4× → 1024 × 768, or 4.84× → 1240 × 930 |
| 3DS top | 400 × 240 | 4.5× → **1800 × 1080** (4× → 1600 × 960) | — |
| 3DS bottom | 320 × 240 | — | 3.875× → **1240 × 930**, 150 px left for our own buttons |
| Wii U GamePad | 854 × 480 | — | 1.45× → 1240 × 697 |
| PS2 (4:3 TV) | 512 × 448 | Draw **at the screen's resolution**, not upscaled: 1440 × 1080 in 4:3, or 16:9 if the game allows | — |

For 3D games, render at the screen's own resolution instead of scaling the console's picture: DBZ draws every target 3.75 × 2.41 times the PS2's size, so 1080p comes out sharp.

The bottom screen is almost square. **Never stretch** a 4:3 or 16:9 picture onto it: use bars, or use the space for buttons.

## Getting adb on the Thor

1. Settings → About → tap **Build number** 7 times. Then Settings → System → **Developer options** → **USB debugging**.
2. Reconnect the cable and accept **Allow USB debugging** on the Thor's screen.
3. If the prompt never appears, use **Wireless debugging** on the same Wi-Fi: pair with the 6-digit code (`adb pair IP:PORT CODE`), then `adb connect IP:PORT` with the main screen's port. It drops when the Thor sleeps.
4. Last resort: the Thor runs a script as root from **Settings → Thor settings → Run script as root**. A one-line script with `settings put global adb_enabled 1` turns USB debugging on.

On macOS, file transfer (MTP) fails while the Thor is locked, and the system's camera service grabs the connection first. To get an `.apk` onto it without adb, serve it on the local network and open the address in the Thor's browser.

With an emulator also attached, pick the device every time: `export ANDROID_SERIAL=<serial>` (`adb devices` lists it).

## Pressing buttons and taking screenshots from the computer

Find the controller's input node, then send presses with `sendevent`:

```bash
adb shell getevent -pl          # the Thor's pad was /dev/input/event9 on ours
adb shell "sendevent /dev/input/event9 1 304 1; sendevent /dev/input/event9 0 0 0; sleep 0.12; sendevent /dev/input/event9 1 304 0; sendevent /dev/input/event9 0 0 0"
```

| Button | Code | Button | Code |
|:--|:--|:--|:--|
| A | 304 | L1 / R1 | 310 / 311 |
| B | 305 | L2 / R2 | 312 / 313 |
| X | 307 | Select / Start | 314 / 315 |
| Y | 308 | D-pad up / down / left / right | 544 / 545 / 546 / 547 |

The Thor's d-pad sends **keys** (544–547). Emulators and many other pads send it as a **hat** axis (`ABS_HAT0X/Y`): handle both.

Each screen has its own physical ID. Get them once, then capture each screen alone:

```bash
adb shell dumpsys SurfaceFlinger --display-id
adb exec-out screencap -d <top screen id> -p > top.png
adb exec-out screencap -d <bottom screen id> -p > bottom.png
```

## Controllers on Android

| Lesson | Why |
|:--|:--|
| Give the sticks a **dead zone** (the larger of 0.15 and the device's `flat`) | Small drift reached the game as movement |
| **Read the triggers from `LTRIGGER`/`RTRIGGER` or `BRAKE`/`GAS`**, and from `Z`/`RZ` only when those are missing | On some pads `Z`/`RZ` are the triggers, and at rest they read as a stick pushed to one side |
| **Release everything when the window loses focus** | A touch on the bottom screen can swallow a button's release, and it stays held |
| **Unplugged controller ports must read as unplugged** | The PS2's buttons are active-low: a port answered with zeros reads as every button held |
| Keep the console's original button layout and show its symbols | Players rejected a swap that "fixed" the layout |

## Debugging on the device

| Tool | How |
|:--|:--|
| **Debug switches without a rebuild** | DBZ reads `Android/data/<package>/files/env.txt` (`KEY=VALUE` lines) at start and sets them as environment variables, so the same switches work on a computer and on the Thor |
| **Watch a value** | A switch that logs a memory word each time it changes (DBZ: `IW_WATCH=addr,…`), with the frame number |
| **Log the input the game reads** | DBZ: `IW_PAD_TRACE=1`. It separates "the Thor sent it wrong" from "the game handled it wrong" |
| **Turn off our extras** | DBZ: `IW_BARE=1` (no cheats, no bottom-screen step). If the bug stays, it is not ours |
| **Compare with an emulator on the same Thor** | Run the same scene in an emulator with the same disc. If the emulator does it too, it is the game; if not, it is the port |
| **Back up saves first** | Saves live in `Android/data/<package>/files`; uninstalling deletes them. Installing over needs the same signing key |

## A virtual Thor

An Android 13 emulator with a 1920 × 1080 screen, plus the bottom one:

```bash
adb emu multidisplay add 1 1240 1080 320 0
```

To use a real controller layout in it, clone the Thor's pad with `uinput` (same names and codes). The emulator's key layout has no entries for 544–547, so send the d-pad as a hat. Good for layout, touch and flows; **not** for performance or GPU bugs.
