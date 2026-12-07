[← Guide](README.md) · [Ready-made code](dual-screen-template/README.md)

# 4. Dual screen

## How it works

The bottom screen is a second Android display. The game runs in an *activity* on the top one; the panel is a **`Presentation`** window on the bottom one. All in the same app.

```mermaid
flowchart LR
    subgraph GAME["Game thread"]
        G[Game] -- "once per frame" --> S[State snapshot]
        C[Command queue] --> G
    end
    subgraph PANEL["Bottom screen"]
        P[Drawing at 30 fps]
        T[Touch]
    end
    S -- read only --> P
    T -- "use item 3" --> C
```

Two rules hold everything together:

1. **The panel never reads the game's memory directly.** The game publishes a copy (the "snapshot") once per frame.
2. **The panel never changes the game directly.** It queues a command, and the game runs it on the next frame.

Without them, you get rare crashes that are impossible to reproduce.

## The 12 rules

| # | Rule | What happens if you ignore it |
|---|---|---|
| 1 | Bottom window with `FLAG_NOT_FOCUSABLE` | One touch below **steals the controller** from the game. Touch still works with the flag |
| 2 | `setCancelable(false)` | The **B button becomes "back" and closes the panel** mid-game |
| 3 | Full screen on the bottom window too | A black strip of about 70 px remains |
| 4 | Find the display by `DISPLAY_CATEGORY_PRESENTATION` | A fixed number breaks on another device |
| 5 | Never use the display the game is on | The panel covers the game |
| 6 | Close the panel in `onPause` and also in `onStop` | Leaked window and app crash |
| 7 | Reopen it if the system closes it | The bottom screen stays dead until the game restarts |
| 8 | When closing on purpose, **clear the reference first** | The close notice arrives late and reopens the panel by mistake |
| 9 | Number every surface created | The late end of the old one erases the new one: permanent black screen |
| 10 | Wrap the opening in `try/catch` | If another app owns the screen, the whole game crashes |
| 11 | Respect the 1240 × 1080 ratio | Stretched image: a real complaint in Metroid Hunters |
| 12 | `FLAG_KEEP_SCREEN_ON` | The bottom screen turns off, since it gets no button presses |

The [template](dual-screen-template/README.md) already handles all of them (rule 11 only for Canvas panels).

## Three ways to draw

| Way | When | Cost |
|---|---|---|
| **View with Canvas** | Health, inventory, lists, simple map. **Start here** | Low |
| **Native SurfaceView** (Vulkan/OpenGL) | 3D map or the game's own graphics | Medium |
| **The game's second image** | DS, 3DS and Wii U, which already have two screens | Already in the game |

With a SurfaceView, the surface stops being valid **as soon as `surfaceDestroyed()` returns**. Wait for drawing to stop before leaving the function, with a time limit (Harvest Moon uses 250 ms).

## Getting data out of the game

| Port type | Technique | Difficulty |
|---|---|---|
| Open-source engine or decompilation | Read variables by name: `player.health` | Easy |
| N64Recomp | Write a C *patch* that runs inside the game | Medium |
| Other recompilations | Find the memory address and read it | Hard |

### Finding addresses

1. Search first: decompilations, cheats, RetroAchievements and randomizers already list many addresses.
2. If there are none, use an emulator with memory search: note your health, take damage, filter what changed, repeat.
3. Confirm in three different places in the game.
4. Tie each address to the **version hash**. On another version, turn the panel off instead of showing garbage.

### Watch out for

| Watch out | Real example |
|---|---|
| **Fake data on the title screen** | Harvest Moon creates a dummy save at boot; the panel must know whether a game is running |
| **Byte order** | N64, GameCube, Wii, X360 and PS3 are *big-endian*; the Thor is *little-endian* |
| **Item number is not image number** | Harvest Moon showed a baby instead of a stone |
| **Snapshot version** | Start the structure with a fixed ID number and a version number |

## Swapping the screens

Some people want the game on the bottom. A `Presentation` **does not open on the main display**; in that case the panel becomes an activity. The game's display is set at launch, so the swap only applies after restarting the app.

Projects disagree about that activity's focus: Minish Cap keeps it focusable, because an unfocused main display causes "app not responding"; FF VII leaves it unfocused and forwards the buttons. **Test on a Thor before choosing.** Our template does not swap screens yet.
