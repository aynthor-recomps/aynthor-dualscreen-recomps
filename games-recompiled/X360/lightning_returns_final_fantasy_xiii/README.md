[← Home](../../../README.md) · [🟢 Ready games](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Lightning Returns: Final Fantasy XIII

🟢 **Ready** · Xbox 360

Native, made for or tested on the Thor, stable according to the author.

| | |
|---|---|
| How it runs | Static recompilation, PowerPC to ARM64 (ReXGlue) |
| Bottom screen | Active schema, ATB, enemy HP and weaknesses, area map |
| Download | [⬇️ v1.2.6](https://github.com/Lazaer-YZY/ff13-lr-recomp/releases) (2026-11-25, 67 MB) |
| Good to know | The Thor is the author's development device |
| Source code | 🟢 Available, 6 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh X360/lightning_returns_final_fantasy_xiii
```

Second-screen code to study first: [CompanionScreen.java](https://github.com/Lazaer-YZY/ff13-lr-recomp/blob/bc1590319ca01b1ee8f68c7a94f98a8b8ff7909a/android/app/src/main/java/com/lrrecomp/android/CompanionScreen.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [ff13-lr-recomp](https://github.com/Lazaer-YZY/ff13-lr-recomp) (main) | [Lazaer-YZY](https://github.com/Lazaer-YZY) |

**Can we publish a modified version?** ✅ Yes (GPL-3.0). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor; write down version, FPS and problems
- [ ] Check that the bottom screen (1240×1080) is not stretched

## Our changes

_None yet._
