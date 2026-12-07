[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Harvest Moon 64

🔵 **Needs Thor work** · Nintendo 64

Native with two screens, but not made for the Thor, or split in two pieces.

| | |
|---|---|
| How it runs | N64: Recompiled |
| Bottom screen | Clock, calendar, money and tools |
| Download | [⬇️ v0.2.0](https://github.com/igawa6/HarvestMoon64Recomp/releases) (2026-08-07, 7 MB) |
| Source code | 🟢 Available, 240 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh N64/harvest_moon_64
```

Second-screen code to study first: [AuxPresentationManager.java](https://github.com/igawa6/HarvestMoon64Recomp/blob/423ae9af9a95322e4f1cf624d54f1b59659c0525/android/app/src/main/java/io/github/hm64recomp/AuxPresentationManager.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [HarvestMoon64Recomp](https://github.com/igawa6/HarvestMoon64Recomp) (main) | [igawa6](https://github.com/igawa6) |
| [HarvestMoon64Recomp](https://github.com/HarvestMoon64Recomp/HarvestMoon64Recomp) (upstream) | [HarvestMoon64Recomp](https://github.com/HarvestMoon64Recomp) |

**Can we publish a modified version?** ✅ Yes (GPL-3.0). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor as it is
- [ ] Fit the interface to the 1240×1080 bottom screen
- [ ] Map the Thor buttons and triggers
- [ ] Merge into a single APK, if it comes in two pieces

## Our changes

_None yet._
