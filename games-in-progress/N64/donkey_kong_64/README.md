[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Donkey Kong 64

🟡 **Almost ready** · Nintendo 64

Native and made for the Thor, but still alpha, beta or an early version.

| | |
|---|---|
| How it runs | N64: Recompiled |
| Bottom screen | Health, collectibles and move buttons |
| Download | [⬇️ v0.3.1-beta](https://github.com/Bownz/Donkey-Kong-64-Recompiled-Android-DS/releases) (2026-11-29, 15 MB) |
| Good to know | Beta tested on the Thor |
| Source code | 🟢 Available, 263 MB · [details](SOURCE.md)<br>vcpkg (package manager) was left out; get it only if the build asks. |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh N64/donkey_kong_64
```

Second-screen code to study first: [DK64Activity.java](https://github.com/Bownz/Donkey-Kong-64-Recompiled-Android-DS/blob/5a1c4eb0686d920783a2525499f3bca18eb63340/app/src/main/java/io/github/bownz/dk64recomp/DK64Activity.java), [SecondScreenPresentation.java](https://github.com/Bownz/Donkey-Kong-64-Recompiled-Android-DS/blob/5a1c4eb0686d920783a2525499f3bca18eb63340/app/src/main/java/io/github/bownz/dk64recomp/SecondScreenPresentation.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [Donkey-Kong-64-Recompiled-Android-DS](https://github.com/Bownz/Donkey-Kong-64-Recompiled-Android-DS) (main) | [Bownz](https://github.com/Bownz) |
| [Donkey-Kong-64-Recompiled](https://github.com/Rainchus/Donkey-Kong-64-Recompiled) (upstream) | [Rainchus](https://github.com/Rainchus) |

**Can we publish a modified version?** ✅ Yes (GPL-3.0). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor and write down what still fails
- [ ] Watch for new versions from the author

## Our changes

_None yet._
