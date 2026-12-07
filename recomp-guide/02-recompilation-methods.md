[← Guide](README.md)

# 2. Recompilation methods

## The four paths

| Method | How it works | Good | Bad | Example |
|---|---|---|---|---|
| **Open-source engine** | Someone rewrote the engine; we use the game's data | The easiest and most stable | Exists only for some games | [Morrowind](../games-recompiled/PC/the_elder_scrolls_iii_morrowind/README.md) |
| **Decompilation** | The source code was rebuilt by hand | Everything can be changed; readable names | Takes years if it does not exist | [The Minish Cap](../games-recompiled/GBA/the_legend_of_zelda_the_minish_cap/README.md) |
| **Static recompilation** | A tool translates the executable to C/C++, compiled to ARM64 | No need to understand the whole game | Unreadable code; needs a console runtime | [Final Fantasy VII](../games-recompiled/PC/final_fantasy_vii/README.md) |
| **Adapted original code** | The game is already ARM64 (Switch); the system is reimplemented | High performance | Hard; one game at a time | [Tears of the Kingdom](../games-in-progress/SWITCH/the_legend_of_zelda_tears_of_the_kingdom/README.md) |

**Emulators do not count.** If the original code is interpreted or translated while the game runs (FEX, Box64, emulator cores), the game goes to the [watchlist](../games-in-progress/WATCHLIST.md).

## Tools by console

| Console | Tool | License | Maturity | Used by |
|---|---|---|---|---|
| **N64** | [N64Recomp](https://github.com/N64Recomp/N64Recomp) + [N64ModernRuntime](https://github.com/N64Recomp/N64ModernRuntime) + [RT64](https://github.com/rt64/rt64) | MIT / GPL-3.0 / MIT | ⭐⭐⭐ | [Banjo](../games-in-progress/N64/banjo_kazooie/README.md), [DK64](../games-in-progress/N64/donkey_kong_64/README.md), [Harvest Moon 64](../games-in-progress/N64/harvest_moon_64/README.md) |
| **Xbox 360** | [ReXGlue SDK](https://github.com/rexglue/rexglue-sdk) | Custom, read it | ⭐⭐⭐ | [Lightning Returns](../games-recompiled/X360/lightning_returns_final_fantasy_xiii/README.md), [GoldenEye](../games-in-progress/X360/goldeneye_007/README.md) |
| **Xbox 360** | [XenonRecomp](https://github.com/hedge-dev/XenonRecomp) | MIT | ⭐⭐⭐ | Reference |
| **Wii** | [Wiicompiled](https://github.com/patchzyy/Wiicompiled) | GPL-3.0 | ⭐⭐⭐ | [Smash Brawl](../games-in-progress/WII/super_smash_bros_brawl/README.md), [WiiDS](../games-recompiled/WII/wiids_collection/README.md) |
| **GameCube / Wii** | [Aurora](https://github.com/encounter/aurora), for decompilations | MIT | ⭐⭐⭐ | [Paper Mario TTYD](../games-in-progress/GCN/paper_mario_the_thousand_year_door/README.md) |
| **PC, 32-bit** | [pcrecomp](https://github.com/sp00nznet/pcrecomp) | MIT | ⭐⭐ | [FF VII](../games-recompiled/PC/final_fantasy_vii/README.md), [Resident Evil 3](../games-recompiled/PC/resident_evil_3_nemesis/README.md) |
| **PS1** | [RecompOne](https://github.com/BlackLabelHQ/RecompOne) | MIT | ⭐⭐ | [Symphony of the Night](../games-in-progress/PS1/castlevania_symphony_of_the_night/README.md) |
| **PS1** | [psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp) | Custom, read it | ⭐⭐ | [Tomba! 2](../games-in-progress/PS1/tomba_2/README.md) |
| **PS2** | [PS2Recomp](https://github.com/ran-j/PS2Recomp) | GPL-3.0 | ⭐⭐ | [Road Trip](../games-in-progress/PS2/road_trip_adventure/README.md), through a fork |
| **GBA** | [gbarecomp](https://github.com/mstan/gbarecomp) | Custom, read it | ⭐⭐ | [Knight of Lodis](../games-in-progress/GBA/tactics_ogre_the_knight_of_lodis/README.md), [DBZ](../games-in-progress/GBA/dragon_ball_z_legacy_of_goku_trilogy/README.md) |
| **PS3** | [ps3recomp](https://github.com/sp00nznet/ps3recomp) | MIT | ⭐ | Ratchet: A Crack in Time, on the watchlist |
| **Xbox** | [xboxrecomp](https://github.com/sp00nznet/xboxrecomp) | MIT | ⭐ | Targets Windows; Android would be our work |
| **DS** | [ndsrecomp](https://github.com/RetroPortingToolKit/ndsrecomp) | Custom, read it | ⭐ pre-alpha | [Metroid Prime: Hunters](../games-in-progress/DS/metroid_prime_hunters/README.md) |
| **Switch, PS4, Wii U** | No general tool; one project per game | — | — | See the game folders |

Maturity is our own rating: ⭐⭐⭐ has several finished games, ⭐⭐ has produced playable ports, ⭐ is just starting.

**Help for decompilations:** [splat](https://github.com/ethteck/splat) splits the binary, [m2c](https://github.com/matt-kempster/m2c) turns assembly into C, [objdiff](https://github.com/encounter/objdiff) compares the result and [decomp-toolkit](https://github.com/encounter/decomp-toolkit) handles GameCube and Wii.

## Is it worth porting?

Add up the points. **7 or more: good candidate. 4 to 6: look closer. Below that: watchlist.** The scale is ours, to compare games with each other.

| Question | Points |
|---|---|
| Is there already a native PC or Android port? | 4 |
| Is there a complete decompilation or open-source engine? | 3 |
| Is there a ⭐⭐⭐ / ⭐⭐ / ⭐ recompiler? | 3 / 2 / 1 |
| Does someone already read the game's memory (map, health)? | 2 |
| Does the game have a map, inventory or menus used all the time? | 2 |
| Does the license allow publishing? | 2 |
| Is it a heavy 3D game (PS3, X360, Switch, PS4)? | −2 |

## First candidates

| Game | Why | Start with |
|---|---|---|
| [Torchlight](../games-in-progress/PC/torchlight/README.md) | Already native, GPL-3.0, and only has a minimap | [Guide 4](04-dual-screen.md) |
| [Harvest Moon: Magical Melody](https://github.com/RodoLy/HMMMGC) | Already has an APK and is GPL-3.0; missing the second screen | [Guide 4](04-dual-screen.md) |
| Super Metroid | MIT reimplementation in C: [snesrev/sm](https://github.com/snesrev/sm) | [Guide 3](03-game-to-apk.md) |
