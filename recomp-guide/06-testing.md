[← Guide](README.md)

# 6. Testing

## Checklist to become 🟢 Ready

**Install**
- [ ] Installs as a single APK
- [ ] Rejects a wrong file with a clear message
- [ ] Updates over the old version without losing saves

**Game**
- [ ] 30 minutes in a row without crashing
- [ ] All buttons, triggers and sticks work
- [ ] Sound without crackling, also after saving
- [ ] Save, close and continue

**Bottom screen**
- [ ] Touching below does **not** take the controller from the game
- [ ] Pressing **B** several times does **not** close the panel
- [ ] No black strip and no stretched image
- [ ] Go to the home screen and back: the panel returns
- [ ] Close and open the lid: the panel returns
- [ ] No fake data on the title screen
- [ ] FPS with and without the panel practically the same

## Test log

Copy it to the game's README.

| Date | Thor model | Version | Performance mode | Average FPS | Problems |
|---|---|---|---|---|---|
| | | | | | |

## Commands

Install over the previous version:

```bash
adb install -r game.apk
```

List the displays (check the bottom screen number and `FLAG_PRESENTATION`):

```bash
adb shell dumpsys display | grep -E "mDisplayId|FLAG_PRESENTATION|Screen-2"
```

See serious errors:

```bash
adb logcat -d | grep -E "FATAL EXCEPTION|AndroidRuntime|SIGSEGV"
```

Find the physical ID of each display, used to take screenshots with `screencap -d`:

```bash
adb shell dumpsys SurfaceFlinger --display-id
```

## Symptom and cause

| Symptom | First suspect |
|---|---|
| The controller stops after touching below | Missing `FLAG_NOT_FOCUSABLE` |
| The panel disappears when pressing B | Missing `setCancelable(false)` |
| Black bottom screen after locking the device | The old surface erased the new one (rule 9) |
| The app closes when minimized | The panel was not closed in `onPause` |
| Black image on top, no error | Renderer never got the surface-ready signal |
| Absurd values in the panel | Byte order or wrong game version |
| FPS drops with the panel | Drawing on the game thread or above 30 fps |

## Without a Thor at hand

[Showdown DS](https://github.com/castdrian/showdown-ds) has scripts that create a **virtual Thor** in the Android Studio emulator. Good for layout and touch; not for measuring performance or testing GPU drivers.
