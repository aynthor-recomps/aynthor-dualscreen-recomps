[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Metroid Prime: Hunters

🟡 **Almost ready** · Nintendo DS

Native and made for the Thor, but still alpha, beta or an early version.

| | |
|---|---|
| How it runs | Static recompilation (ndsrecomp) |
| Bottom screen | Original touch screen |
| Download | [⬇️ v0.2.5](https://github.com/aabrole/HuntersRecomp/releases) (2026-09-06, 102 MB) |
| Good to know | Some parts fall back to an interpreter |
| Source code | 🟠 Partial, 11 MB · [details](SOURCE.md)<br>The app is in `source/` and the engine in `source-extra/`. The SDL2 link points to the author's computer and must be redone. |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh DS/metroid_prime_hunters
```

Second-screen code to study first: [MyGame.java](https://github.com/aabrole/HuntersRecomp/blob/7482c7013b14b18e17864521ceb1a079c172499c/app/src/main/java/com/thor/mph/MyGame.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [HuntersRecomp](https://github.com/aabrole/HuntersRecomp) (main) | [aabrole](https://github.com/aabrole) |

**Can we publish a modified version?** ✅ Yes (GPL-3.0). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor and write down what still fails
- [ ] Watch for new versions from the author

## Our changes

_None yet._
