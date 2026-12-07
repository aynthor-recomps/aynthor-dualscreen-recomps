[← Guide](README.md)

# 3. From game to APK

## The six stages

| Stage | What to do | Done when |
|---|---|---|
| **1. Base** | Get the game running on a PC with the chosen project | It reaches the menu on the PC |
| **2. Compile** | Compile the code for `arm64-v8a` with the NDK | It produces the `.so` library |
| **3. Boot** | Minimal app: full screen, landscape, loads the `.so` | It shows the first image |
| **4. Play** | Controller, sound, saves and choosing the game files | You can play for 30 minutes |
| **5. Dual screen** | Apply the [template](dual-screen-template/README.md) | The panel shows real data |
| **6. Publish** | Sign, test, write the game page and credits | It passes the [checklist](06-testing.md) |

## What to install

| Tool | Version used in the FF7 port |
|---|---|
| JDK | 17 |
| Gradle / Android plugin | 8.9 / 8.7.3 |
| Android NDK | 28.2 (clang 19) |
| CMake | 3.30 |
| Android platform | 35 |

[Android Studio](https://developer.android.com/studio) installs the Android SDK, the NDK and CMake. Other projects may need other versions: check each game's own README.

## Minimal app setup

```groovy
android {
    compileSdk 35
    defaultConfig {
        minSdk 26          // extra displays through ActivityOptions
        targetSdk 33       // the Thor's Android
        ndk { abiFilters 'arm64-v8a' }
    }
}
```

In `AndroidManifest.xml`, the game activity needs these attributes. Without `configChanges`, plugging in a controller or rotating the screen **restarts the game**.

```xml
<activity
    android:name=".GameActivity"
    android:exported="true"
    android:screenOrientation="sensorLandscape"
    android:launchMode="singleTask"
    android:configChanges="orientation|screenSize|screenLayout|smallestScreenSize|keyboard|keyboardHidden|navigation|uiMode|density|fontScale|locale|layoutDirection" />
```

## Inside a static recompilation

```mermaid
flowchart LR
    A[Original executable] --> B[Find the functions]
    B --> C[Translate to C]
    C --> D[Compile to ARM64]
    R[Runtime: video, sound,<br/>files, controller] --> E
    D --> E[.so library]
    E --> F[APK]
```

The **runtime** is most of the work: it answers the calls the game used to make to the console or to Windows.

### Where the game code is generated

| Option | Good | Bad | Example |
|---|---|---|---|
| **On the Thor itself** | The APK carries no game code; no PC needed | The APK carries a compiler; takes minutes | FF VII, Bloodborne, Silksong |
| **On a PC, by the player** | Simple APK | The player needs a PC | GTA V |
| **Beforehand, by us** | Install and play | The APK contains code derived from the game: **highest legal risk** | Avoid |

**Our default choice: on the Thor itself.**

## Known traps

| Problem | Cause | Fix | Source |
|---|---|---|---|
| Black screen, no error in the log | The renderer waits for a "surface ready" signal that an SDL update removed | Mark every change made to third-party code and recheck after updating | Harvest Moon 64 |
| 32-bit game fails to reserve memory | Android uses parts of the low 4 GB: `0x12C00000–0x32C00000` and from `0x6FF00000` | Put the game memory at `0x33000000–0x6B000000` | FF VII |
| Invalid pointers in a 32-bit game | `malloc` returns addresses above 4 GB | Custom allocator in the low range | FF VII |
| The second session crashes | The game initializes only once per process | Run the game in a separate process (`android:process=":game"`) | FF VII |
| Stack overflow | Recompiled code uses a lot of stack | Game thread with a 64 MB stack | FF VII |
| The build breaks in helper tools | The build uses Android's clang where it needs the PC's | Separate PC tools from Android tools | Banjo, HM64 |
| Texture limit error | Mobile GPUs accept fewer descriptors | Reduce the cache (RT64: from 8192 to 1024) | Harvest Moon 64 |
| Saves vanish on uninstall | They live in the app's private folder | Offer export or a chosen folder | Banjo |
| Controls only work after touching the screen | The game waits for "mouse capture" | Capture automatically on Android | Metroid Hunters |

## GPU driver

Adreno devices can use **Turnip**, an open-source driver, without root, through [libadrenotools](https://github.com/bylaws/libadrenotools) (BSD-2).

| Rule | Why |
|---|---|
| Start with the system driver | Fewer variables when chasing bugs |
| Try Turnip if there is a graphics bug | Some games here only look right with it |
| Allow going back to the system driver | A bad driver keeps the app from opening |

## Game files

1. Ask for the file with Android's picker (`ACTION_OPEN_DOCUMENT`), with no storage permission.
2. Check the **SHA-1 or SHA-256 hash** and warn if the version is wrong.
3. Copy it to the app's private folder.
4. **Never** put a ROM, ISO, BIOS or extracted art in the APK or in this repository.
