[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Torchlight

🔵 **Needs Thor work** · PC

Native with two screens, but not made for the Thor, or split in two pieces.

| | |
|---|---|
| How it runs | Engine rebuilt on OGRE |
| Bottom screen | Minimap only |
| Download | [⬇️ 1.2.0](https://github.com/GreenSwampDweller/torchlight-rekindled/releases) (2026-11-18, 6 MB) |
| Good to know | Good candidate for inventory and skills |
| Source code | 🟢 Available, 50 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh PC/torchlight
```

Second-screen code to study first: [GameActivity.java](https://github.com/GreenSwampDweller/torchlight-rekindled/blob/90c53c97e8cd5504ade1ae7f6c4d920442aa0e0a/android/java/port/android/GameActivity.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [torchlight-rekindled](https://github.com/GreenSwampDweller/torchlight-rekindled) (main) | [GreenSwampDweller](https://github.com/GreenSwampDweller) |

**Can we publish a modified version?** ✅ Yes (GPL-3.0). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor as it is
- [ ] Fit the interface to the 1240×1080 bottom screen
- [ ] Map the Thor buttons and triggers
- [ ] Merge into a single APK, if it comes in two pieces

## Our changes

_None yet._
