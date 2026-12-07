[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Crash Team Racing

🟡 **Almost ready** · PlayStation

Native and made for the Thor, but still alpha, beta or an early version.

| | |
|---|---|
| How it runs | Native port of the decompilation |
| Bottom screen | Track map, positions, items and speedometer |
| Download | [⬇️ v0.1.0](https://github.com/igawa6/ctr-native-android/releases) (2026-08-30, 8 MB) |
| Good to know | Version 0.1.0 |
| Source code | 🟢 Available, 50 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh PS1/crash_team_racing
```

Second-screen code to study first: [CTRNativeActivity.java](https://github.com/igawa6/ctr-native-android/blob/2d2cf3cd18529d7117f4177b95a47390f85ccc51/android/app/src/main/java/com/ctrnative/CTRNativeActivity.java), [CTRDSPresentation.java](https://github.com/igawa6/ctr-native-android/blob/2d2cf3cd18529d7117f4177b95a47390f85ccc51/android/app/src/main/java/com/ctrnative/CTRDSPresentation.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [ctr-native-android](https://github.com/igawa6/ctr-native-android) (main) | [igawa6](https://github.com/igawa6) |
| [ctr-native-android](https://github.com/Simon358/ctr-native-android) (upstream) | [Simon358](https://github.com/Simon358) |

**Can we publish a modified version?** ✅ Yes (GPL-3.0). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor and write down what still fails
- [ ] Watch for new versions from the author

## Our changes

_None yet._
