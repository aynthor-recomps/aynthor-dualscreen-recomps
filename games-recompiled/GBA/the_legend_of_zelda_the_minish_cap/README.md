[← Home](../../../README.md) · [🟢 Ready games](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# The Legend of Zelda: The Minish Cap

🟢 **Ready** · Game Boy Advance

Native, made for or tested on the Thor, stable according to the author.

| | |
|---|---|
| How it runs | Native port of the decompilation |
| Bottom screen | Map, quest status and touch inventory |
| Download | [⬇️ v1.2](https://github.com/samyost1/tmc-android/releases) (2026-08-19, 27 MB) |
| Good to know | The APK is debug-signed |
| Source code | 🟢 Available, 30 MB · [details](SOURCE.md)<br>Two pieces are private, but the build treats them as optional. |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh GBA/the_legend_of_zelda_the_minish_cap
```

Second-screen code to study first: [SecondScreenManager.java](https://github.com/samyost1/tmc-android/blob/7dbd15b797e60c2a6d9f8517bff782b2e70c67a4/android/app/src/main/java/dev/picori/tmc/SecondScreenManager.java), [SecondScreenPresentation.java](https://github.com/samyost1/tmc-android/blob/7dbd15b797e60c2a6d9f8517bff782b2e70c67a4/android/app/src/main/java/dev/picori/tmc/SecondScreenPresentation.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [tmc-android](https://github.com/samyost1/tmc-android) (main) | [samyost1](https://github.com/samyost1) |
| [tmc-android](https://github.com/Raekwon1603/tmc-android) (upstream) | [Raekwon1603](https://github.com/Raekwon1603) |

**Can we publish a modified version?** ✅ Yes (GPL). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor; write down version, FPS and problems
- [ ] Check that the bottom screen (1240×1080) is not stretched

## Our changes

_None yet._
