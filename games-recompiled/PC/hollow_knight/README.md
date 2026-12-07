[← Home](../../../README.md) · [🟢 Ready games](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Hollow Knight

🟢 **Ready** · PC

Native, made for or tested on the Thor, stable according to the author.

| | |
|---|---|
| How it runs | Same-version Unity rebuild, ARM64 |
| Bottom screen | HUD, map, inventory, charms and dialogue |
| Download | [⬇️ 1.0.3](https://github.com/igawa6/dualsouls/releases) (2026-08-23, 34 MB) |
| Good to know | Uses your GOG/Steam copy, version 1.5.12620 |
| Source code | 🟠 Partial, under 1 MB · [details](SOURCE.md)<br>Only the second-screen and enhancement scripts. The rest comes from the Unity game and the patch published by the author. |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh PC/hollow_knight
```

Second-screen code to study first: [HKAux.java](https://github.com/igawa6/dualsouls/blob/5c22451435b772acde0c7e6456f9019bc1baef73/Assets/Plugins/Android/HKAux.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [dualsouls](https://github.com/igawa6/dualsouls) (main) | [igawa6](https://github.com/igawa6) |

**Can we publish a modified version?** ✅ Yes (MIT). Keep the license notice and the credits.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor; write down version, FPS and problems
- [ ] Check that the bottom screen (1240×1080) is not stretched

## Our changes

_None yet._
