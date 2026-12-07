[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# The Legend of Zelda: Twilight Princess

🔵 **Needs Thor work** · GameCube

Native with two screens, but not made for the Thor, or split in two pieces.

| | |
|---|---|
| How it runs | Native port of the decompilation (Dusklight) |
| Bottom screen | Maps, inventory and Wii U style collection |
| Download | [⬇️ v2.0.3-ds-3.0.3](https://github.com/igawa6/dusklight/releases) (2026-10-06, 62 MB) |
| Good to know | Mature; mentions the Thor only as an example |
| Source code | 🟢 Available, 99 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh GCN/the_legend_of_zelda_twilight_princess
```

Second-screen code to study first: [DuskActivity.java](https://github.com/igawa6/dusklight/blob/edaf1f405ee8477d2074c36a3fbf0a32aade75c0/platforms/android/app/src/main/java/com/twilitrealm/dusk/DuskActivity.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [dusklight](https://github.com/igawa6/dusklight) (main) | [igawa6](https://github.com/igawa6) |
| [dusklight](https://github.com/TwilitRealm/dusklight) (upstream) | [TwilitRealm](https://github.com/TwilitRealm) |

**Can we publish a modified version?** ✅ Yes (CC0-1.0). Keep the license notice and the credits.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor as it is
- [ ] Fit the interface to the 1240×1080 bottom screen
- [ ] Map the Thor buttons and triggers
- [ ] Merge into a single APK, if it comes in two pieces

## Our changes

_None yet._
