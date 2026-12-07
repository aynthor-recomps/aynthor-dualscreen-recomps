[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# The Legend of Zelda: The Wind Waker HD

🔵 **Needs Thor work** · Wii U

Native with two screens, but not made for the Thor, or split in two pieces.

| | |
|---|---|
| How it runs | Static recompilation, PowerPC to ARM64 |
| Bottom screen | GamePad screen fitted to the panel |
| Download | [⬇️ v0.9.9f](https://github.com/GreenNaugahyde/ZeldaWWHDRecompAndroid/releases) (2026-11-28, 76 MB) |
| Good to know | Already fixes the Thor aspect ratio; close to 1.0 |
| Source code | 🟢 Available, 36 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh WIIU/the_legend_of_zelda_the_wind_waker_hd
```

Second-screen code to study first: [DrcDisplay.java](https://github.com/GreenNaugahyde/ZeldaWWHDRecompAndroid/blob/f662672ca450aebccb9b68f327902c2c6eefa1b4/android/app/src/main/java/org/wwhdrecomp/app/DrcDisplay.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [ZeldaWWHDRecompAndroid](https://github.com/GreenNaugahyde/ZeldaWWHDRecompAndroid) (main) | [GreenNaugahyde](https://github.com/GreenNaugahyde) |
| [ZeldaWWHDRecomp](https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp) | [ZeldaWWHDRecomp](https://github.com/ZeldaWWHDRecomp) |

**Can we publish a modified version?** ✅ Yes (MPL-2.0). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor as it is
- [ ] Fit the interface to the 1240×1080 bottom screen
- [ ] Map the Thor buttons and triggers
- [ ] Merge into a single APK, if it comes in two pieces

## Our changes

_None yet._
