[← Guide](README.md)

# 5. Bottom-screen design

## By type of game

| Genre | Always show | Touch actions | Get ideas from |
|---|---|---|---|
| **Adventure / Zelda** | Map, hearts, items | Equip item, mark map | [Minish Cap](../games-recompiled/GBA/the_legend_of_zelda_the_minish_cap/README.md), [Twilight Princess](../games-in-progress/GCN/the_legend_of_zelda_twilight_princess/README.md) |
| **Turn-based RPG** | Party, HP/MP, map | Menus, speed, swap member | [FF VII](../games-recompiled/PC/final_fantasy_vii/README.md), [Pokémon Emerald](../games-in-progress/GBA/pokemon_emerald/README.md) |
| **Action RPG** | Health, equipment, shortcuts | Potions, weapons, map | [Dark Souls II](../games-in-progress/X360/dark_souls_ii_scholar_of_the_first_sin/README.md), [Dragon Age](../games-in-progress/X360/dragon_age_origins/README.md) |
| **Western RPG** | Map, inventory, journal | Use, equip, read | [Morrowind](../games-recompiled/PC/the_elder_scrolls_iii_morrowind/README.md), [Fallout 2](../games-recompiled/PC/fallout_2/README.md) |
| **Metroidvania** | Explored map, items, % | Mark the map, swap charm | [Hollow Knight](../games-recompiled/PC/hollow_knight/README.md), [Symphony](../games-in-progress/PS1/castlevania_symphony_of_the_night/README.md) |
| **3D platformer** | Collectibles, lives, % | Special moves | [Banjo](../games-in-progress/N64/banjo_kazooie/README.md), [DK64](../games-in-progress/N64/donkey_kong_64/README.md) |
| **Racing** | Track, positions, speedometer | Almost nothing: hands are busy | [Crash Team Racing](../games-in-progress/PS1/crash_team_racing/README.md) |
| **Shooter** | Ammo, radar, health | Swap weapon, quick save | [Half-Life](../games-in-progress/PC/half_life/README.md), [Halo](../games-in-progress/XBOX/halo_combat_evolved/README.md) |
| **Fighting** | Score, damage, time | Between rounds | [Smash Brawl](../games-in-progress/WII/super_smash_bros_brawl/README.md), [Fight Night](../games-in-progress/XBOX/fight_night_round_3/README.md) |
| **Strategy** | Minimap, resources, building | **Full command panel** | [Red Alert](../games-in-progress/PC/command_and_conquer_red_alert_and_tiberian_dawn/README.md), [Age of Empires II](../games-in-progress/PC/age_of_empires_ii/README.md) |
| **Management / farming** | Calendar, money, tasks | Build, organize | [Harvest Moon 64](../games-in-progress/N64/harvest_moon_64/README.md), [Caesar III](../games-recompiled/PC/caesar_iii/README.md) |
| **Cards** | Hand and shop | **The whole game by touch** | [Balatro](../games-recompiled/PC/balatro/README.md) |
| **Horror** | Map, health, ammo | Inventory | [Resident Evil 3](../games-recompiled/PC/resident_evil_3_nemesis/README.md), [P.T.](../games-in-progress/PS4/pt_silent_hills/README.md) |

Strategy and card games gain the most: the touch screen replaces the mouse.

## Reusable blocks

Build each one once and you can assemble a panel for almost any game.

| Block | Needs to know | Difficulty |
|---|---|---|
| Health or energy bar | Current and maximum value | ⭐ |
| Counter (coins, ammo) | One number | ⭐ |
| Quest list | Quest numbers and texts | ⭐⭐ |
| Inventory grid | Items, amounts, icons | ⭐⭐ |
| Map with position | Coordinates, current room, map image | ⭐⭐⭐ |
| Equip by touch | The **game function** that equips | ⭐⭐⭐ |
| Hide the top HUD | Where the game draws its HUD | ⭐⭐⭐ |

## Screen layout

```
┌──────────────── 1240 px ────────────────┐
│  Health ███████░░  Coins 250    Room 12 │  status: 130 px
├─────────────────────────────────────────┤
│                                         │
│              TAB CONTENT                │  main: 790 px
│         (map, items, quests)            │
│                                         │
├─────────────┬─────────────┬─────────────┤
│     MAP     │    ITEMS    │   QUESTS    │  tabs: 160 px
└─────────────┴─────────────┴─────────────┘
```

| Do | Avoid |
|---|---|
| Use the game's own colors, fonts and icons, read from the player's copy | Generic art that clashes |
| Tabs at the bottom, within thumb reach | Menus with several levels |
| A neutral screen on the title and during videos | Old data from the previous save |
| Let players turn the panel off | Forcing its use |
| Dark background | Bright white, which dazzles |

## Build order

| Version | Delivers |
|---|---|
| **0.1** | The panel opens and shows health or a counter |
| **0.2** | Full status, read only |
| **0.3** | Map with position |
| **0.5** | Inventory, read only |
| **0.8** | Touch actions |
| **1.0** | The game's look, top HUD hidden, tested from start to finish |
