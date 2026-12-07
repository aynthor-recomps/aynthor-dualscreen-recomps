[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Castlevania: Symphony of the Night

🔵 **Needs Thor work** · PlayStation

Native with two screens, but not made for the Thor, or split in two pieces.

| | |
|---|---|
| How it runs | Static recompilation (RecompOne) |
| Bottom screen | Map, equipment and relics |
| Download | [⬇️ v0.22](https://github.com/pettersdark/SymphonyRecomp-DUAL/releases) (2026-11-23, 42 MB) |
| Good to know | Experimental |
| Source code | 🟢 Available, 43 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh PS1/castlevania_symphony_of_the_night
```

Second-screen code to study first: [CompanionDisplayManager.cs](https://github.com/pettersdark/SymphonyRecomp-DUAL/blob/1b145efd3884e643a366c3dbca80145e8bca48f6/Android/CompanionDisplayManager.cs).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [SymphonyRecomp-DUAL](https://github.com/pettersdark/SymphonyRecomp-DUAL) (main) | [pettersdark](https://github.com/pettersdark) |

**Can we publish a modified version?** ⛔ No license found. **Ask the author before publishing a modified version.**

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor as it is
- [ ] Fit the interface to the 1240×1080 bottom screen
- [ ] Map the Thor buttons and triggers
- [ ] Merge into a single APK, if it comes in two pieces

## Our changes

_None yet._
