[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Minecraft

🔵 **Needs Thor work** · PC

Native with two screens, but not made for the Thor, or split in two pieces.

| | |
|---|---|
| How it runs | Rust rewrite of the Java client |
| Bottom screen | Minimap, inventory and crafting |
| Download | [⬇️ v1.0.7](https://github.com/NaiSenshin/ShulkDS/releases) (2026-12-07, 39 MB) |
| Good to know | Built for the Retroid Pocket Duo; its README calls Thor support partial |
| Source code | 🟢 Available, 63 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh PC/minecraft
```

Second-screen code to study first: [SecondaryDisplay.java](https://github.com/NaiSenshin/ShulkDS/blob/cf493f9889b7fdb362938e19b45c75b37ed49f0d/packaging/android/java/io/github/juanluci/starling/SecondaryDisplay.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [ShulkDS](https://github.com/NaiSenshin/ShulkDS) (main) | [NaiSenshin](https://github.com/NaiSenshin) |
| [AynThorSecondScreen](https://github.com/exojosh/AynThorSecondScreen) | [exojosh](https://github.com/exojosh) |

**Can we publish a modified version?** ✅ Yes (MIT + LGPL-3.0). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor as it is
- [ ] Fit the interface to the 1240×1080 bottom screen
- [ ] Map the Thor buttons and triggers
- [ ] Merge into a single APK, if it comes in two pieces

## Our changes

_None yet._
