[← Home](../../../README.md) · [🟢 Ready games](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Hollow Knight: Silksong

🟢 **Ready** · PC

Native, made for or tested on the Thor, stable according to the author.

| | |
|---|---|
| How it runs | Compiled to ARM64 through IL2CPP on the device (20 to 30 min) |
| Bottom screen | Interactive map, inventory, crests, tasks and journal |
| Download | [⬇️ v2.2.0](https://github.com/jakobkhansen/SilksongAndroid/releases) (2026-12-03, 67 MB) |
| Good to know | Tested on the Thor; also targets other devices |
| Source code | 🟢 Available, 3 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh PC/hollow_knight_silksong
```

Second-screen code to study first: [DualScreenV2.cs](https://github.com/jakobkhansen/SilksongAndroid/blob/48692ee6eaa5b0d4b6582c303f5460a620e2da8a/tools/silksong-patches/src/dualscreen/DualScreenV2.cs).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [SilksongAndroid](https://github.com/jakobkhansen/SilksongAndroid) (main) | [jakobkhansen](https://github.com/jakobkhansen) |

**Can we publish a modified version?** ✅ Yes (MIT). Keep the license notice and the credits.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor; write down version, FPS and problems
- [ ] Check that the bottom screen (1240×1080) is not stretched

## Our changes

_None yet._
