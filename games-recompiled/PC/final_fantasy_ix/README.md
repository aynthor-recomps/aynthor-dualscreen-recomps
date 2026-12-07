[← Home](../../../README.md) · [🟢 Ready games](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Final Fantasy IX

🟢 **Ready** · PC

Native, made for or tested on the Thor, stable according to the author.

| | |
|---|---|
| How it runs | Game code (with Memoria) on a custom engine, no Unity |
| Bottom screen | Party, location, enemy HP, world map and shortcuts |
| Download | [⬇️ v1.0.10](https://github.com/bhuiyah/ff9-recomp-android/releases) (2026-12-07, 47 MB) |
| Good to know | thor-ffix is the older alternative and needs Proton/DroidDeck |
| Source code | 🟢 Available, 3 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh PC/final_fantasy_ix
```

Second-screen code to study first: [GameActivity.java](https://github.com/bhuiyah/ff9-recomp-android/blob/7e77d8947a4ecb8a45fb5dd42dd0909bea009c45/android/app/src/main/java/com/ff9recomp/GameActivity.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [ff9-recomp-android](https://github.com/bhuiyah/ff9-recomp-android) (main) | [bhuiyah](https://github.com/bhuiyah) |
| [thor-ffix](https://github.com/harmssi/thor-ffix) | [harmssi](https://github.com/harmssi) |

**Can we publish a modified version?** ✅ Yes (GPL-3.0). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor; write down version, FPS and problems
- [ ] Check that the bottom screen (1240×1080) is not stretched

## Our changes

_None yet._
