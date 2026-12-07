[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# The Legend of Zelda: A Link to the Past

🔵 **Needs Thor work** · Super Nintendo

Native with two screens, but not made for the Thor, or split in two pieces.

| | |
|---|---|
| How it runs | C reimplementation (zelda3) |
| Bottom screen | Map, dungeons and touch inventory |
| Download | [⬇️ v2.0](https://github.com/samyost1/zelda3-android/releases) (2026-07-24, 10 MB) |
| Good to know | Mature. Moon Pearl is another port, with no documented second screen |
| Source code | 🟢 Available, 52 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh SNES/the_legend_of_zelda_a_link_to_the_past
```

Second-screen code to study first: [SecondScreenPresentation.java](https://github.com/samyost1/zelda3-android/blob/4c9aeb8d5568af134230662bd9c05912e151967a/app/src/main/java/com/dishii/zelda3/SecondScreenPresentation.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [zelda3-android](https://github.com/samyost1/zelda3-android) (main) | [samyost1](https://github.com/samyost1) |
| [moonpearl](https://github.com/DoutorRaposo/moonpearl) | [DoutorRaposo](https://github.com/DoutorRaposo) |
| [zelda3-android](https://github.com/Waterdish/zelda3-android) (upstream) | [Waterdish](https://github.com/Waterdish) |

**Can we publish a modified version?** ⛔ No license found. **Ask the author before publishing a modified version.**

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor as it is
- [ ] Fit the interface to the 1240×1080 bottom screen
- [ ] Map the Thor buttons and triggers
- [ ] Merge into a single APK, if it comes in two pieces

## Our changes

_None yet._
