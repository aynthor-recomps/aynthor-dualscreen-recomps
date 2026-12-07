[← Home](../../../README.md) · [🟢 Ready games](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Final Fantasy VII

🟢 **Ready** · PC

Native, made for or tested on the Thor, stable according to the author.

| | |
|---|---|
| How it runs | Static recompilation of the Steam .exe, done on the Thor itself |
| Bottom screen | Party, location, enemy HP, world map and shortcuts |
| Download | [⬇️ v2.0.22](https://github.com/bhuiyah/ff7-recomp-android/releases) (2026-12-07, 100 MB) |
| Good to know | The 120 FPS mode is experimental |
| Source code | 🟢 Available, 5 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh PC/final_fantasy_vii
```

Second-screen code to study first: [GameActivity.java](https://github.com/bhuiyah/ff7-recomp-android/blob/6218a39b63a6467d871bd02d9055e3b820c706d2/android/app/src/main/java/com/ff7recomp/GameActivity.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [ff7-recomp-android](https://github.com/bhuiyah/ff7-recomp-android) (main) | [bhuiyah](https://github.com/bhuiyah) |

**Can we publish a modified version?** ✅ Yes (GPL-3.0). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor; write down version, FPS and problems
- [ ] Check that the bottom screen (1240×1080) is not stretched

## Our changes

_None yet._
