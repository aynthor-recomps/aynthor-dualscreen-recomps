<div align="center">

# 🎮 AYN Thor Dual-Screen Games

**Native Android games that use both screens. No emulators.**

[![Ready](https://img.shields.io/badge/ready-{{N_READY}}-2EA043?style=for-the-badge)](#-ready-to-play) [![In progress](https://img.shields.io/badge/in_progress-{{N_WIP}}-D29922?style=for-the-badge)](#-in-progress) [![Watchlist](https://img.shields.io/badge/watchlist-{{N_WATCH}}-6E7781?style=for-the-badge)](games-in-progress/WATCHLIST.md)

**English** · [Português](README.pt-BR.md)

</div>

## 🎯 Goal

Working native recompilations, **on macOS first** (to test on a computer), **then on Android for the two screens of the AYN Thor**. This library collects the ports that already exist; our own are in [aynthor-recomps](https://github.com/aynthor-recomps).

## 🧭 Where to go

| I want to… | Go to |
|:--|:--|
| 🟢 **Play a finished game** | [games-recompiled](games-recompiled/README.md) |
| 🚧 **See games that are not 100% yet** | [games-in-progress](games-in-progress/README.md) |
| 🛠️ **Make a new game for the Thor** | [recomp-guide](recomp-guide/README.md) |
| ⚪ **See games with no native port yet** | [Watchlist](games-in-progress/WATCHLIST.md) |

## 🕹️ Games by console

Click a number to see the games.

{{GRID}}

> [!NOTE]
> Status comes from what each author published, checked on {{DATE}}. We have not tested the games on a Thor yet.

## 🟢 Ready to play

Finished and stable, according to their authors.

{{READY}}

## 🚧 In progress

Native games that are not 100% yet. 🟡 **Almost ready:** made for the Thor, still alpha, beta or an early version. 🔵 **Needs Thor work:** runs on two screens, but was not made for the Thor, or comes in two pieces. 🟣 **Being made by us:** our own port, not tested on a real Thor yet.

{{WIP}}

## ❓ How to play

1. Pick a game above and open its **Download** link, on the author's page.
2. Install the `.apk` file on your Thor.
3. Open it and follow the author's instructions to add **your own copy** of the game. No game files are included here.

## 📂 How this repository is organized

```text
games-recompiled/      🟢 ready games, by console
games-in-progress/     🚧 games that are not 100% yet, by console
recomp-guide/          🛠️ how to make new dual-screen ports
ports/                 🟣 our own ports, each in its own repository (not stored here)
download.sh            gets the source code of a game
prepare-build.sh       copies it to a folder where it can be built
save.sh                saves our changes to a game
```

Want to change a game? See [how to change a game](recomp-guide/09-change-a-game.md).

## 🙏 Credits

All the merit belongs to the original authors, credited on every game page. Games belong to their owners.

Lists used as sources: [Dual-Screen-Games](https://github.com/codm2000/Dual-Screen-Games) and [GAFT](https://andreyvelsk.github.io/GAFT/).
