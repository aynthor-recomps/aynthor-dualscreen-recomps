[← Home](../../../README.md) · [🚧 Games in progress](../../README.md) · [🛠️ Recomp guide](../../../recomp-guide/README.md)

# Chrono Trigger

🔵 **Needs Thor work** · Android

Native with two screens, but not made for the Thor, or split in two pieces.

| | |
|---|---|
| How it runs | Official Play Store game with a host app |
| Bottom screen | Map, party and battle menu |
| Download | [⬇️ v0.8](https://github.com/kalenjohnson/chrono-duo/releases) (2026-12-03, 2 MB) |
| Good to know | Needs the official game installed |
| Source code | 🟢 Available, 4 MB · [details](SOURCE.md) |
| Tested by us | Not yet |

## Work on this game

From the repository root:

```bash
./download.sh ANDROID/chrono_trigger
```

Second-screen code to study first: [SecondScreenManager.java](https://github.com/kalenjohnson/chrono-duo/blob/4ee21511092c19c57b3943695a80c5da984414f6/app/src/main/java/com/kalenjohnson/chronoduo/SecondScreenManager.java), [SecondScreenPresentation.java](https://github.com/kalenjohnson/chrono-duo/blob/4ee21511092c19c57b3943695a80c5da984414f6/app/src/main/java/com/kalenjohnson/chronoduo/SecondScreenPresentation.java).

See [how to change a game](../../../recomp-guide/09-change-a-game.md).

## Credits

All the merit belongs to the original authors.

| Project | Author |
|---|---|
| [chrono-duo](https://github.com/kalenjohnson/chrono-duo) (main) | [kalenjohnson](https://github.com/kalenjohnson) |

**Can we publish a modified version?** ✅ Yes (MIT). Keep the license notice and the credits.

The game belongs to its owners. No game files are stored here; everyone uses their own copy.

## To do

- [ ] Test on a Thor as it is
- [ ] Fit the interface to the 1240×1080 bottom screen
- [ ] Map the Thor buttons and triggers
- [ ] Merge into a single APK, if it comes in two pieces

## Our changes

_None yet._
