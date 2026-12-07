[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Dragon Ball Z: The Legacy of Goku Trilogy

🟡 **Almost ready** · Game Boy Advance

Native and made for the Thor, but still alpha, beta or an early version.

| | |
|---|---|
| How it runs | Static GBA recompilations in one app |
| Bottom screen | Inventory, map, quests and status |
| Download | [⬇️ v1.0.0](https://github.com/erpiopio/LegacyTrilogy-Thor/releases) (2026-11-21, 63 MB) |
| Good to know | Buu's Fury is still experimental; debug APK; needs a GBA BIOS |
| Source code | 🟠 Partial, 257 MB · [details](SOURCE.md)<br>The app that joins the three games uses prebuilt engines. The source of each game is in `source-extra/`. |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh GBA/dragon_ball_z_legacy_of_goku_trilogy
```

Second-screen code to study first: [Legacy2MenuPresentation.java](https://github.com/erpiopio/Legacy-of-Goku-II-Android/blob/2de07d1751a9143aa60bb6bab7cefc713586f440/android/app/src/main/java/org/erpiopio/legacygoku2/thor/Legacy2MenuPresentation.java), [Legacy1SecondScreenProvider.java](https://github.com/erpiopio/DragonBallZLegacyOfGokuI-Thor/blob/879cd4d99721a472bc27c7c95edbbd5e1a1fa2cd/android/app/src/main/java/org/erpiopio/legacygoku1/thor/Legacy1SecondScreenProvider.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [LegacyTrilogy-Thor](https://github.com/erpiopio/LegacyTrilogy-Thor) (main) | [erpiopio](https://github.com/erpiopio) |
| [BuusFury-Thor](https://github.com/erpiopio/BuusFury-Thor) | [erpiopio](https://github.com/erpiopio) |
| [Legacy-of-Goku-II-Android](https://github.com/erpiopio/Legacy-of-Goku-II-Android) | [erpiopio](https://github.com/erpiopio) |

**Can we publish a modified version?** ⛔ No license found. **Ask the author before publishing a modified version.**

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor and write down what still fails
- [ ] Watch for new versions from the author

## Our changes

_None yet._
