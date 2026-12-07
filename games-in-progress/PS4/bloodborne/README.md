[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Bloodborne

🟡 **Almost ready** · PlayStation 4

Native and made for the Thor, but still alpha, beta or an early version.

| | |
|---|---|
| How it runs | Code converted to ARM64 on the device (about 6 min on the Thor) |
| Bottom screen | Map with position, lamps and items |
| Download | [⬇️ android-2.4.1](https://github.com/ducvd89/Bloodborne-Android/releases) (2026-12-07, 58 MB) |
| Good to know | Experimental, says the author; the emerytech fork is a Thor edition |
| Source code | 🟢 Available, 181 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh PS4/bloodborne
```

Second-screen code to study first: [AtlasScreen.java](https://github.com/ducvd89/Bloodborne-Android/blob/307fbf99866d3675dea9099dc9c5ce3f0406ebd1/tools/android/frontend/src/com/ducvd89/bloodborne/AtlasScreen.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [Bloodborne-Android](https://github.com/ducvd89/Bloodborne-Android) (main) | [ducvd89](https://github.com/ducvd89) |
| [Bloodborne-Android](https://github.com/emerytech/Bloodborne-Android) | [emerytech](https://github.com/emerytech) |
| [bloodborne_pc](https://github.com/deadinside28/bloodborne_pc) (upstream) | [deadinside28](https://github.com/deadinside28) |

**Can we publish a modified version?** ✅ Yes (GPL-2.0). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor and write down what still fails
- [ ] Watch for new versions from the author

## Our changes

_None yet._
