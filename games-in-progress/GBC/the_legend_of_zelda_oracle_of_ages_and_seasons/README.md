[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# The Legend of Zelda: Oracle of Ages and Seasons

🔵 **Needs Thor work** · Game Boy Color

Native with two screens, but not made for the Thor, or split in two pieces.

| | |
|---|---|
| How it runs | Rebuilt C code, with a Game Boy core still inside |
| Bottom screen | Maps, inventory and guide |
| Download | [⬇️ v1.0.15](https://github.com/kirby-letsgo/oracles-decomp/releases) (2026-12-03, 27 MB) |
| Good to know | Mature; the dual-screen docs target the Retroid |
| Source code | 🟢 Available, 39 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh GBC/the_legend_of_zelda_oracle_of_ages_and_seasons
```

Second-screen code to study first: [CompanionScreen.java](https://github.com/kirby-letsgo/oracles-decomp/blob/741c3fa2cc4f814223e386b4e8617cdd039bb72d/android/app/src/main/java/org/oracles/CompanionScreen.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [oracles-decomp](https://github.com/kirby-letsgo/oracles-decomp) (main) | [kirby-letsgo](https://github.com/kirby-letsgo) |

**Can we publish a modified version?** ✅ Yes (GPL-3.0). Keep the credits and the same license, and **publish the source of your changes**.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor as it is
- [ ] Fit the interface to the 1240×1080 bottom screen
- [ ] Map the Thor buttons and triggers
- [ ] Merge into a single APK, if it comes in two pieces

## Our changes

_None yet._
