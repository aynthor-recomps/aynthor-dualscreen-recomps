[← Guide](README.md)

# 11. Our workflow, game by game

How [Dragon Ball Z: Infinite World and Budokai 4](https://github.com/aynthor-recomps/dragon-ball-z-infinite-world) was made, as the recipe for the next ports (Ocarina of Time 3D is next, in `ports/ocarina-3d`).

## The order

| Step | Where | Done when |
|:-:|:--|:--|
| 1 | **macOS**, two windows (top and bottom screen) | The game plays, driven by scripted input |
| 2 | **Virtual Thor** (see [field notes](10-thor-field-notes.md#a-virtual-thor)) | Both screens, touch and the app's flows work |
| 3 | **Real Thor** over adb | Fights or levels checked with the [debug switches](10-thor-field-notes.md#debugging-on-the-device) |
| 4 | **Converter** for macOS, Windows and Android | It makes the game from the player's own disc |
| 5 | **Release** and the game's page | The [README pattern](#the-readme-pattern) below is filled in |

The computer comes first because each test there takes seconds. Keep the same graphics path everywhere: DBZ draws with OpenGL ES on Android and through [ANGLE](https://github.com/google/angle) (Metal) on macOS and Windows, so a bug seen on the Mac is the Thor's bug too.

**Automate the input from the start.** DBZ reads button presses from a file (`IW_PAD_CMD`) on the computer, and from `sendevent` on the Thor. A test is a script, so it can run again after every fix, and nobody has to play through it.

**Take screenshots of the game's window only**, never the whole screen.

## Where things live

| Place | What |
|:--|:--|
| `ports/<game>` | Each port is its own repository in [aynthor-recomps](https://github.com/aynthor-recomps). `ports/` is ignored by this collection |
| This collection | Lists the port under **Made by us** in the home README |
| `recomp-guide` | What we learn, so the next port starts ahead |

The port's repository holds sources, tools and docs only. **Never** a disc image, a ROM, keys, BIOS files or code generated from the game.

## Game versions and mods

One port can play several versions of a game if it knows where each one keeps things.

- **Identify the disc by its executable** (DBZ: the name of the program file in the disc's root, `SLUS_218.42` or `SLES_444.44`), and refuse an unknown one with a clear message.
- **Map a version's addresses from the base version's.** DBZ's Budokai 4 is a mod of the European release: `tools/port/align.py` and `retarget.py` match its functions to the USA game's and write `config/budokai4.map`. The runtime is written once, for the base version, and the map moves it.
- **Write down which version was tested** (DBZ: Infinite World USA, SLUS-21842; Budokai 4 0.5.8.5).
- Regional versions differ in more than text: addresses, and sometimes code and timing.

## The converter

Players get a converter, not the game: it turns **their own disc** into the game on their own device. No download holds code from the game.

| Piece | DBZ |
|:--|:--|
| The game's code to C | Our recompiler (`tools/iwrecomp`), run on the player's device |
| C compiler | [zig](https://ziglang.org), shipped in the converter, for macOS, Windows and Android (aarch64) |
| The converter's own code | Python. On Android it is python.org's Python build for Android inside an app |
| macOS and Windows builds | GitHub Actions (`converter.yml`) |
| Android build | Locally: the Actions' `android-kit`, then `make_kit.py KIT src` and `converter/android/build.sh` |
| Signing | Each device makes its own key and keeps it, so a new conversion installs over the old one. Lose it and players must uninstall, losing saves |
| Updates | The converter stamps the generated code with the tools' version, so after an update it makes the code again by itself |

Test a new converter by converting with it, not only by building it, and check the generated code where a fix landed.

## Releases

- Tags `vX.Y`, one per converter version. The READMEs link to `releases/latest/download/<file>`, so they never need a new link.
- Release notes say what changed for the player, and whether they must convert again.
- Commits are authored by the maintainer, with no co-author trailers.

## The README pattern

Short, and in this order, in English and Portuguese:

1. Title, one line on what it is, the language switch.
2. **Contents** (an index).
3. **Download**: one table, one row per device.
4. **What's better than an emulator**: five or six bullets.
5. **AYN Thor models**: Lite, base, Pro and Max, each with 🟢 tested / 🟡 expected / 🔴 does not run, and what was measured.
6. **How to install**: four steps, pictures inside a collapsed section.
7. **Controls and extras**: keyboard tables collapsed.
8. **What's new**: one line per version.
9. **Credits and license**.

Long explanations go to `docs/`, not to the README.
