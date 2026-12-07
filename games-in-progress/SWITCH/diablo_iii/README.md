[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Diablo III

🟡 **Almost ready** · Nintendo Switch

Native and made for the Thor, but still alpha, beta or an early version.

| | |
|---|---|
| How it runs | Switch ARM64 code with reimplemented system services |
| Bottom screen | Touch panel: inventory, map, quests |
| Download | [⬇️ v0.1.0](https://github.com/harmssi/thor-d3/releases) (2026-11-06, 13 MB) |
| Good to know | Version 0.1.0; tested up to Act 1 |
| Source code | 🟢 Available, 26 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh SWITCH/diablo_iii
```

Second-screen code to study first: [ThorScreens.java](https://github.com/harmssi/thor-d3/blob/30cd288052d615f9361f30563c882d026aa2a231/dm/android/app/src/main/java/com/xiaoboluo/d2r/ThorScreens.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [thor-d3](https://github.com/harmssi/thor-d3) (main) | [harmssi](https://github.com/harmssi) |
| [diablo3-port](https://github.com/Desm0nt/diablo3-port) | [Desm0nt](https://github.com/Desm0nt) |
| [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) | [igawa6](https://github.com/igawa6) |

**Can we publish a modified version?** ✅ Yes (MIT). Keep the license notice and the credits.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor and write down what still fails
- [ ] Watch for new versions from the author

## Our changes

_None yet._
