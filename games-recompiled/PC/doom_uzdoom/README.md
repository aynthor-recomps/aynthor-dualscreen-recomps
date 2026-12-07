[← Home](../../../README.md) · [🟢 Ready games](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Doom (UZDoom)

🟢 **Ready** · PC

Native, made for or tested on the Thor, stable according to the author.

| | |
|---|---|
| How it runs | UZDoom open-source engine |
| Bottom screen | Automap, status bar and screen swap |
| Download | [⬇️ 2.9.1-ds.1.0.2](https://github.com/andreyvelsk/com.mobilerpgpack.phone/releases) (2026-06-10, 92 MB) |
| Good to know | Covers Doom, Heretic, Hexen, Strife and Chex Quest |
| Source code | 🟢 Available, 397 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh PC/doom_uzdoom
```

Second-screen code to study first: [SecondScreenPresentationController.kt](https://github.com/andreyvelsk/com.mobilerpgpack.phone/blob/b426c93675418ab6876f1ce8137cbb084cef0738/app/src/main/java/com/mobilerpgpack/phone/engine/activity/SecondScreenPresentationController.kt).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [com.mobilerpgpack.phone](https://github.com/andreyvelsk/com.mobilerpgpack.phone) (main) | [andreyvelsk](https://github.com/andreyvelsk) |
| [com.mobilerpgpack.phone](https://github.com/sandstranger/com.mobilerpgpack.phone) (upstream) | [sandstranger](https://github.com/sandstranger) |

**Can we publish a modified version?** ✅ Yes (GPL-3.0). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor; write down version, FPS and problems
- [ ] Check that the bottom screen (1240×1080) is not stretched

## Our changes

_None yet._
