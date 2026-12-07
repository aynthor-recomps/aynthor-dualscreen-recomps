[← Home](../../../README.md) · [🟢 Ready games](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# AM2R

🟢 **Ready** · PC

Native, made for or tested on the Thor, stable according to the author.

| | |
|---|---|
| How it runs | ARM64 port rebuilt from your files |
| Bottom screen | Map, ammo and energy |
| Download | [⬇️ v1.6.4](https://github.com/PatchDev-AM2ARM/AM2ARM/releases) (2026-12-03, 615 MB) |
| Good to know | The project lists the Thor as tested; the Autopatcher is the legacy version |
| Source code | 🟢 Available, 117 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh PC/am2r
```

Second-screen code to study first: [AM2RThor.java](https://github.com/PatchDev-AM2ARM/AM2ARM/blob/8ac28ce026ae580d8b1b1376425076b2c5170108/game/android/dual-screen/extensions/AM2RThor/AndroidSource/Java/AM2RThor.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [AM2ARM](https://github.com/PatchDev-AM2ARM/AM2ARM) (main) | [PatchDev-AM2ARM](https://github.com/PatchDev-AM2ARM) |
| [AM2R-Autopatcher-Android](https://github.com/PatchDev-AM2ARM/AM2R-Autopatcher-Android) | [PatchDev-AM2ARM](https://github.com/PatchDev-AM2ARM) |

**Can we publish a modified version?** ✅ Yes (MIT). Keep the license notice and the credits.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor; write down version, FPS and problems
- [ ] Check that the bottom screen (1240×1080) is not stretched

## Our changes

_None yet._
