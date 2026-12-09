[← Home](../README.md)

# 🛠️ Recompilation guide for the AYN Thor

Everything needed to turn a game into a native Android app that uses both Thor screens, based on ports that already work.

## Start here

| I want to… | Read |
|:--|:--|
| **Port a new game** | [Your first port](#your-first-port), below |
| **Change a game that is already here** | [Change a game](09-change-a-game.md) |
| **Add the bottom screen to a game** | [Dual screen](04-dual-screen.md), then copy the [template](dual-screen-template/README.md) |
| **See how other ports did it** | [Reference code](08-reference-code.md) |
| **Follow the method of our own ports** | [Our workflow](11-our-workflow.md), [Thor field notes](10-thor-field-notes.md) and [Recompiler pitfalls](12-recompiler-pitfalls.md) |

## Your first port

| Step | What to do | Guide |
|:-:|:--|:--|
| 1 | Choose a game and score it | [Recompilation methods](02-recompilation-methods.md#is-it-worth-porting) |
| 2 | Find a decompilation, an open-source engine or a recompiler for it | [Recompilation methods](02-recompilation-methods.md) |
| 3 | Copy the [new game template](new-game-template/README.md) and fill in the port plan | [Port plan](new-game-template/PORT_PLAN.md) |
| 4 | Get it running on a PC, then on the Thor | [From game to APK](03-game-to-apk.md) |
| 5 | Add the bottom screen | [Dual screen](04-dual-screen.md) |
| 6 | Decide what the bottom screen shows | [Bottom-screen design](05-bottom-screen-design.md) |
| 7 | Test and publish, with credits | [Testing](06-testing.md) and [Licenses](07-licenses.md) |

```mermaid
flowchart TD
    A[Choose a game] --> B{Native port exists?}
    B -- Yes --> F[Add the second screen]
    B -- No --> C{Open engine or decompilation?}
    C -- Yes --> D[Compile for Android ARM64]
    C -- No --> E{Recompiler for that console?}
    E -- Yes --> D
    E -- No --> X[Watchlist]
    D --> F
    F --> G[Test on the Thor]
    G --> H[Publish with credits]
```

## All guides

| # | Guide | Answers |
|:-:|:--|:--|
| 1 | [Thor hardware](01-thor-hardware.md) | What are the screens, the chip and the limits? |
| 2 | [Recompilation methods](02-recompilation-methods.md) | Can this game be ported? With which tool? |
| 3 | [From game to APK](03-game-to-apk.md) | What are the steps until it runs on Android? |
| 4 | [Dual screen](04-dual-screen.md) | How do I use the bottom screen without breaking the game? |
| 5 | [Bottom-screen design](05-bottom-screen-design.md) | What should it show for this type of game? |
| 6 | [Testing](06-testing.md) | How do I check it and find bugs? |
| 7 | [Licenses](07-licenses.md) | What can we publish? |
| 8 | [Reference code](08-reference-code.md) | Where is the code of the ports that work? |
| 9 | [Change a game](09-change-a-game.md) | How do I edit a game from this collection? |
| 10 | [Thor field notes](10-thor-field-notes.md) | The four models, screen sizes per console, adb, controllers, debugging on the device |
| 11 | [Our workflow](11-our-workflow.md) | How we make a port, from macOS to the converter and the release |
| 12 | [Recompiler pitfalls](12-recompiler-pitfalls.md) | Bugs a recompilation adds, and how we found them |

## Ready-made pieces

| Folder | What for |
|:--|:--|
| [dual-screen-template](dual-screen-template/README.md) | Reusable second-screen code (Java and C++) |
| [new-game-template](new-game-template/README.md) | Blank game page and port plan |
| [tools](tools) | Scripts behind `download.sh`, `save.sh` and the game tables |

## Where this comes from

Pages 10 to 12 come from our own ports, measured on a real Thor ([Dragon Ball Z](https://github.com/aynthor-recomps/dragon-ball-z-infinite-world), 2026-12). The rest comes from other projects' code and notes, read on 2026-12-07.

| Project | What it teaches |
|:--|:--|
| [Harvest Moon 64](https://github.com/igawa6/HarvestMoon64Recomp/blob/HEAD/docs/PORT_NOTES.md) | Native surface on the bottom screen and sending the game state |
| [The Minish Cap](https://github.com/samyost1/tmc-android) | Controller focus, screen swap and panel recovery |
| [Banjo-Kazooie](https://github.com/AurelioB/BanjoRecomp-Android/tree/HEAD/docs) | Panel architecture, folders and GPU drivers |
| [Final Fantasy VII](https://github.com/bhuiyah/ff7-recomp-android/blob/HEAD/docs/NOTES.md) | Complete diary of a PC port, measured on the Thor |
| [Lightning Returns](https://github.com/Lazaer-YZY/ff13-lr-recomp) | Xbox 360 and the real cost of the second screen |
| [Metroid Prime Hunters](https://github.com/aabrole/HuntersRecomp/blob/HEAD/docs/FEEDBACK-ROUND-1.md) | Problems real players found |
| [Showdown DS](https://github.com/castdrian/showdown-ds) | Screen measurements and a virtual Thor |
