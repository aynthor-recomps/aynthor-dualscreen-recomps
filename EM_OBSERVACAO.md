# Em observação

67 jogos que ainda **não têm pasta** no acervo. Quando um deles virar nativo e jogável, ganha pasta e vai para o [README](README.md).

| | Situação | Jogos |
|---|---|---|
| 🟠 | [Base incompleta](#-base-incompleta): nativo, mas falta APK, segunda tela ou lançamento | 6 |
| 🟣 | [Emulador embutido](#-emulador-embutido): é um APK, mas com emulador ou tradutor dentro | 11 |
| 🔴 | [Depende de emulador ou PC](#-depende-de-emulador-ou-pc): precisa de outro app ou de um computador | 50 |

## 🟠 Base incompleta

Os mais próximos de entrar no acervo.

| Jogo | Plataforma | Situação | Tela de baixo | Projeto original | Licença |
|---|---|---|---|---|---|
| Dark Cloud | PS2 | Port da decompilação (Chronicle). Feito para o Thor, mas sem APK: só falta compilar (script pronto para Linux) | Itens, armas e troca de personagem | [Chronicle-Dual-Screen](https://github.com/SirTobyGirl/Chronicle-Dual-Screen) de SirTobyGirl, [Chronicle](https://github.com/TheMoonPeople/Chronicle) de TheMoonPeople | Nenhuma detectada |
| Harvest Moon Magical Melody | GCN | Recompilação nativa, com APK. Falta a segunda tela | Nenhuma documentada | [HMMMGC](https://github.com/RodoLy/HMMMGC) de RodoLy | GPL-3.0 |
| Luigi's Mansion | GCN | Recompilação nativa sobre Aurora. Sem APK nas releases | Não documentada no README | [LMRecomp-Dualscreen](https://github.com/sirbilliams/LMRecomp-Dualscreen) de sirbilliams | Nenhuma detectada |
| N.O.V.A. HD | ANDROID | Jogo Android original modificado. Repositório fora do ar (404) e a versão publicada empacotava os dados do jogo | Controles de visor tático | [N.O.V.A.-HD-Reborn](https://github.com/Retro-Recomp/N.O.V.A.-HD-Reborn) (fora do ar) de Retro-Recomp | Desconhecida |
| Ratchet and Clank A Crack in Time | PS3 | Recompilação estática (ps3recomp). O README fala em versão Android, mas não há APK nas releases | Armas, mapa e status, segundo as listas | [RACiT](https://github.com/HighDrexler/RACiT) de HighDrexler | MIT |
| Super Smash Bros. Ultimate | SWITCH | Código ARM64 reescrito para Android. Só builds de teste; o projeto diz não ter lançamento público | Cartões dos lutadores | [peanuts-native](https://github.com/elliott-groves/peanuts-native) de elliott-groves, [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6 | MIT |

## 🟣 Emulador embutido

Algumas listas os chamam de "port", mas não são nativos.

| Jogo | Plataforma | Situação | Tela de baixo | Projeto original | Licença |
|---|---|---|---|---|---|
| Diablo II | PC | APK com Wine e Box64 embutidos | Personagem, skills, quests e inventário | [thor-d2](https://github.com/harmssi/thor-d2) de harmssi | MIT |
| Digimon World 2003 | PS1 | Emulador PCSX-ReARMed embutido | Batalha, mapas, parceiros e guia | [DW3-DS-Android](https://github.com/rsigristc/DW3-DS-Android) de rsigristc | GPL-3.0 |
| EarthBound | SNES | Emulador LakeSnes embutido. O visual engana: é emulador por baixo | Mapa, party, inventário e objetivo | [EarthboundDS](https://github.com/dylosama/EarthboundDS) de dylosama | MIT |
| The Elder Scrolls V: Skyrim | PC | APK com Wine/Proton e FEX/Box64 | Mapa, inventário e HUD | [SkyrimSE-DualScreen](https://github.com/Plus-Cloud/SkyrimSE-DualScreen) de Plus-Cloud, [SkyrimWebMonitor](https://github.com/andreyvelsk/SkyrimWebMonitor) de andreyvelsk | GPL-3.0 |
| Gravity Rush 2 | PS4 | APK único, mas o código x86 roda em FEXCore. Alpha; trocar o FEXCore por código convertido, como fez o Bloodborne | Mapa, missões e talismãs | [GR2port-android](https://github.com/gabew100/GR2port-android) de gabew100 | GPL-2.0 |
| Kirby's Adventure | NES | Emulador NES embutido | Baralho de habilidades | [KirbyDeck](https://github.com/juryduty2/KirbyDeck) de juryduty2 | Nenhuma detectada |
| Motherload | PC | Emulador de Flash Ruffle | Painel ao vivo | [drillpod](https://github.com/AliasGprime/drillpod) de AliasGprime | MIT |
| Resident Evil 2 | GCN | Emulador Dolphin modificado | Mapa, vida e inventário | [RE2DS](https://github.com/mesho3d/RE2DS) de mesho3d | GPL-2.0+ |
| Shadow of the Colossus | PS4 | APK único com FEXCore e base shadPS4. Testado no Odin 3, não no Thor | Nenhuma documentada | [ShadowOfTheColossus-Android](https://github.com/AjncSystem/ShadowOfTheColossus-Android) de AjncSystem | GPL-2.0 |
| Super Metroid | SNES | RetroArch com bsnes-hd. Existe a reimplementação snesrev/sm como base para um port nativo | Mapa, itens e munição | [super_metroid-android](https://github.com/Raekwon1603/super_metroid-android) de Raekwon1603, [RetroArch](https://github.com/Raekwon1603/RetroArch) de Raekwon1603, [sm](https://github.com/snesrev/sm) de snesrev, [smz3-universe](https://github.com/doctor-utsugi/smz3-universe) de doctor-utsugi | MIT |
| World of Warcraft | PC | Cliente Windows ARM64 sobre Wine. O processador roda nativo; só o Windows é traduzido | Mapa, quests, bolsas e chat | [DS-Forever](https://github.com/Jreese702/DS-Forever) de Jreese702, [AYN-Thor-WoW-Launcher](https://github.com/wyattabuntjer/AYN-Thor-WoW-Launcher) de wyattabuntjer, [wow-forever-android](https://github.com/jaredgei/wow-forever-android) de jaredgei | GPL-3.0 |

## 🔴 Depende de emulador ou PC

Servem de referência: o desenho da tela de baixo pode ser reaproveitado em um port.

| Jogo | Plataforma | Situação | Tela de baixo | Projeto original | Licença |
|---|---|---|---|---|---|
| Animal Crossing New Horizons | SWITCH | Emulador Eden Duo (Switch) | Inventário, Critterpedia, receitas e mapa | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| The Binding of Isaac Repentance | SWITCH | Emulador Eden Duo (Switch) | Mapa, itens e cartas | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Castlevania Belmont's Curse | SWITCH | Emulador Eden Duo (Switch) | Mapa e equipamento | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Chained Echoes | SWITCH | Emulador Eden Duo (Switch) | Mapa, turnos e habilidades | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Crash Team Racing Nitro-Fueled | SWITCH | Emulador Eden Duo (Switch) | Pista, posições e velocímetro | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Cult of the Lamb | SWITCH | Emulador Eden Duo (Switch) | Culto, seguidores e inventário | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Dave the Diver | SWITCH | Emulador Eden Duo (Switch) | Mapa, oxigênio e carga | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Digimon Story Time Stranger | SWITCH | Emulador Eden Duo (Switch) | Party, missões e guia | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Dragon Quest III HD-2D | SWITCH | Emulador Eden Duo (Switch) | Mapa, party e mochila | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Fallout 4 | PC | Camada Windows (Wine/Proton) | Pip-Boy | [thor-pipboy](https://github.com/harmssi/thor-pipboy) de harmssi | Nenhuma detectada |
| Fallout New Vegas | PC | GameNative (Wine) | Pip-Boy completo | [FNVDS](https://github.com/EdJones01/FNVDS) de EdJones01 | GPL-3.0 |
| Farming Simulator | SWITCH | Emulador Eden Duo (Switch) | Mapa, garagem e finanças | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Final Fantasy Resonance | SWITCH | Emulador Eden Duo (Switch) | Mapa, party e batalha | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Final Fantasy XII | PC | GameNative (Wine) | Mapa, gambits, licenças e equipamento | [ffxii-thor-companion](https://github.com/Cybranfox/ffxii-thor-companion) de Cybranfox | MIT |
| Final Fantasy XIV | PC | Jogo no PC, painel via rede local | Barra de ações, mapa e chat | [thor-xiv-companion](https://github.com/PhyroPhyro/thor-xiv-companion) de PhyroPhyro | MIT |
| Fire Emblem Engage | SWITCH | Emulador Eden Duo (Switch) | Exército, unidades e mapas | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Fire Emblem Three Houses | SWITCH | Emulador Eden Duo (Switch) | Mapas, unidades e calendário | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| GTA IV e V | PC | Wine/Proton. Para o GTA V há a recompilação FivePocket | Vida, munição, rádio e armas | [GrandTheftCompanion](https://github.com/BrianJr03/GrandTheftCompanion) de BrianJr03 | GPL-3.0 |
| Hades | PC | GameNative (Wine) | Bênçãos, corrida e progresso | [underworld-companion](https://github.com/gbppimentel-dev/underworld-companion) de gbppimentel-dev | MIT |
| Kirby's Return to Dream Land Deluxe | SWITCH | Emulador Eden Duo (Switch) | Fase, habilidades e mapa | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| The Legend of Zelda: Breath of the Wild | SWITCH | Emulador Eden Duo (Switch) | Mapa, inventário e quests | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| The Legend of Zelda: Echoes of Wisdom | SWITCH | Emulador Eden Duo (Switch) | Mapa, ecos e itens | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| The Legend of Zelda: Link's Awakening | SWITCH | Emulador Eden Duo (Switch) | Inventário e mapa | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| The Legend of Zelda: Skyward Sword HD | SWITCH | Emulador Eden Duo (Switch) | Espada por toque, mapas e itens | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Mario and Luigi Brothership | SWITCH | Emulador Eden Duo (Switch) | Mapas, itens e equipamento | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Mario Kart 8 Deluxe | SWITCH | Emulador Eden Duo (Switch) | Posições, mapa e item | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Metroid Dread | SWITCH | Emulador Eden Duo (Switch) | Mapa, itens e zonas EMMI | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Metroid Prime Remastered | SWITCH | Emulador Eden Duo (Switch) | Mapa, visores e log | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Monster Hunter Portable 3rd | PSP | PPSSPP e app de consulta | Base de dados, sem ligação ao jogo | [MHP3ThorCompanion](https://github.com/waillio-pers/MHP3ThorCompanion) de waillio-pers | MIT |
| Monster Sanctuary | SWITCH | Emulador Eden Duo (Switch) | Mapa, combate e time | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| My Time at Sandrock | SWITCH | Emulador Eden Duo (Switch) | Calendário, missões e inventário | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| New Pokémon Snap | SWITCH | Eden Duo | Mapas, Photodex e pedidos | [snap-companion](https://github.com/gbppimentel-dev/snap-companion) de gbppimentel-dev | MIT |
| Octopath Traveler 0 | SWITCH | Emulador Eden Duo (Switch) | Mapa, party e batalha | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Persona 3 Portable | SWITCH | Emulador Eden Duo (Switch) | Menus, batalha e mapa | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Persona 5 Royal | SWITCH | Emulador Eden Duo (Switch) | Habilidades, confidentes e mapa | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Pokémon Brilliant Diamond e Shining Pearl | SWITCH | Emulador Eden Duo (Switch) | Pokétch, party e mapa | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Pokémon Legends Arceus | SWITCH | Emulador Eden Duo (Switch) | Mapa, Pokédex e pesquisa | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Pokémon Legends Z-A | SWITCH | Emulador Eden Duo (Switch) | Party, mapa e missões | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Pokémon Mystery Dungeon Rescue Team DX | SWITCH | Emulador Eden Duo (Switch) | Time, masmorra e missões | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Pokémon Sword e Shield | SWITCH | Emulador Eden Duo (Switch) | Party, Pokédex e mapa | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Project Zomboid | PC | Zomdroid mais mod e app | Inventário, criação, status e veículo | [ZomboidDS](https://github.com/Space001000/ZomboidDS) de Space001000 | GPL-3.0 |
| Resident Evil 4 | SWITCH | Emulador Eden Duo (Switch) | Mapa, maleta e munição | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Sephiria | PC | Jogo de PC mais mod e app | Vida, mapa e mochila | [SephiriaCompanion](https://github.com/SibiryakovSA/SephiriaCompanion) de SibiryakovSA | Nenhuma detectada |
| Star Ocean The Second Story R | SWITCH | Emulador Eden Duo (Switch) | Party, mapa e batalha | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Super Mario Bros Wonder | SWITCH | Emulador Eden Duo (Switch) | Progresso da fase e coletáveis | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Super Mario Odyssey | SWITCH | Emulador Eden Duo (Switch) | Mapa, luas e tarefas | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| VA-11 Hall-A | SWITCH | Emulador Eden Duo (Switch) | Preparo de drinks e retratos | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Xenoblade Chronicles 3 | SWITCH | Emulador Eden Duo (Switch) | Mapa, party e quests | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Xenoblade Chronicles X | SWITCH | Emulador Eden Duo (Switch) | FrontierNav, party e Skell | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |
| Yoru Tomosu | SWITCH | Emulador Eden Duo (Switch) | Histórico de diálogo e galeria | [eden-duo-companions](https://github.com/igawa6/eden-duo-companions) de igawa6, [eden-duo](https://github.com/igawa6/eden-duo) de igawa6 | GPL-3.0 |

## Fora das listas

- **Emuladores de uso geral:** [WatermelonDS](https://github.com/SapphireRhodonite/WatermelonDS), [Azahar](https://github.com/SapphireRhodonite/azahar) (3DS), [cemu-plus](https://github.com/danielcamilo1/cemu-plus) e [Fractal](https://github.com/dfdx047/Fractal) (Wii U), [Vita3K](https://github.com/SapphireRhodonite/Vita3K), [PPSSPP-Duo](https://github.com/mkaflowski/PPSSPP-Duo), [Flycast](https://github.com/ItsRetroPup/flycast) (Dreamcast), [gba-duo](https://github.com/khumam/gba-duo), [gba-ds](https://github.com/kyannon/gba-ds), [RetroDS](https://github.com/iosue-iulianus/retro-ds), [hakuX DS](https://github.com/iosue-iulianus/hakux-ds) (Xbox) e [PokeDaisy](https://pokedaisy.com/). 
- **Apps, ferramentas e guias:** não são jogos. A lista completa está no [GAFT](https://andreyvelsk.github.io/GAFT/).
- **Jogos Android comuns, ainda não verificados:** [CLOVER THE UnLUCKY](https://cl0verdev.itch.io/clover-the-unlucky) e [Zeewolf-style Helicopter Game](https://play.google.com/store/apps/details?id=com.bhg.game).
