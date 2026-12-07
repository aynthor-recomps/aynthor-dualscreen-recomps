[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Paper Mario: The Thousand-Year Door

🔵 **Needs Thor work** · GameCube

Native with two screens, but not made for the Thor, or split in two pieces.

| | |
|---|---|
| How it runs | Port of the decompilation |
| Bottom screen | The game's full menus |
| Download | [⬇️ v0.6.0](https://github.com/LLCOOLT/paper-cut/releases) (2026-11-28, 108 MB) |
| Good to know | The Thor crash fixes were not tested on a Thor by the author |
| Source code | 🟢 Available, 141 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh GCN/paper_mario_the_thousand_year_door
```

Second-screen code to study first: [TtydCompanion.java](https://github.com/LLCOOLT/paper-cut/blob/d0e47f5c5360a5450f736100d73471a00f75a175/port/android/app/src/main/java/dev/ttyd/port/TtydCompanion.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [paper-cut](https://github.com/LLCOOLT/paper-cut) (main) | [LLCOOLT](https://github.com/LLCOOLT) |

**Can we publish a modified version?** ✅ Yes (MIT). Keep the license notice and the credits.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor as it is
- [ ] Fit the interface to the 1240×1080 bottom screen
- [ ] Map the Thor buttons and triggers
- [ ] Merge into a single APK, if it comes in two pieces

## Our changes

_None yet._
