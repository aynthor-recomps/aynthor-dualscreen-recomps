[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Pokémon (generations 1 to 3)

🔵 **Needs Thor work** · Game Boy

Native with two screens, but not made for the Thor, or split in two pieces.

| | |
|---|---|
| How it runs | Native LÖVE/Lua recreation |
| Bottom screen | Map, Pokédex and touch battles (Kanto Gear mod) |
| Download | [⬇️ v0.4.9](https://github.com/bryanthaboi/gen1recomp/releases) (2026-12-04, 44 MB) |
| Good to know | Two pieces: APK and mod |
| Source code | 🟢 Available, 199 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh GB/pokemon_gen_1_to_3
```

Second-screen code to study first: [GameActivity.java](https://github.com/bryanthaboi/gen1recomp/blob/c394f69954a71de29491ad9fe0a37272c69bfcb0/mobile/android/love/src/main/java/org/love2d/android/GameActivity.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [gen1recomp](https://github.com/bryanthaboi/gen1recomp) (main) | [bryanthaboi](https://github.com/bryanthaboi) |
| [kanto-gear](https://github.com/AverageConsumer/kanto-gear) | [AverageConsumer](https://github.com/AverageConsumer) |

**Can we publish a modified version?** ✅ Yes (GPL). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor as it is
- [ ] Fit the interface to the 1240×1080 bottom screen
- [ ] Map the Thor buttons and triggers
- [ ] Merge into a single APK, if it comes in two pieces

## Our changes

_None yet._
