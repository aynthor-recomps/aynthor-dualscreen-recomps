[← Guide](README.md)

# 9. Change a game

This repository does not store the authors' code. It records **the exact version of each project** and keeps **only our changes**. Three scripts do the work. They need Git and Python 3 (plus `rsync` for step 3), and were tested on macOS.

| Step | Command | What it does |
|:-:|:--|:--|
| 1 | `./download.sh PC/balatro` | Downloads the game's source into its `source/` folder and applies our changes |
| 2 | | Edit the files in `source/` |
| 3 | `./prepare-build.sh PC/balatro` | Copies the source to `~/thor-build/`, a path without spaces. Build there |
| 4 | `./save.sh PC/balatro` | Saves the difference to `changes/changes.patch` |
| 5 | | Commit and push |

Tips:

- Part of the name is enough: `./download.sh balatro`. With no name, `./download.sh` lists every game.
- Always edit in `source/`, not in the build copy: `save.sh` only looks at `source/`.
- Each game builds differently. Follow the README inside its `source/` folder.

## Adding or moving a game

1. Put its folder in `games-recompiled/CONSOLE/` (ready) or `games-in-progress/CONSOLE/` (everything else), starting from the [template](new-game-template/README.md).
2. Edit [catalog.json](tools/catalog.json). Status is `ready`, `almost` or `adapt`.
3. Rebuild the tables:

```bash
python3 recomp-guide/tools/build_catalog.py
```
