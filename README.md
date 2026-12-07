<div align="center">

# 🎮 Acervo AYN Thor

**Jogos nativos para Android, feitos para duas telas**

![Jogos](https://img.shields.io/badge/jogos-76-5865F2?style=for-the-badge) ![Prontos](https://img.shields.io/badge/prontos-19-2EA043?style=for-the-badge) ![Quase prontos](https://img.shields.io/badge/quase_prontos-41-D29922?style=for-the-badge) ![Genéricos](https://img.shields.io/badge/genéricos-16-1F6FEB?style=for-the-badge)

[🟢 Prontos](#-pronto) · [🟡 Quase prontos](#-quase-pronto) · [🔵 Genéricos](#-genérico) · [📂 Por sistema](#-por-sistema) · [🧩 Base técnica](_BASE/README.md) · [⚪ Em observação](EM_OBSERVACAO.md)

</div>

---

A meta é cada jogo ser **um APK nativo, com a tela de baixo feita para o Thor, sem emulador**. Clique no nome de um jogo para abrir a pasta dele.

> [!IMPORTANT]
> A classificação vem do que os autores publicaram até 07/12/2026. Nada foi testado por nós em um Thor ainda. Onde se lê "pronto", entenda "pronto segundo o autor".

## 📊 Resumo

| | Situação | Jogos | O que significa | O que fazemos |
|:-:|:--|:-:|:--|:--|
| 🟢 | **[Pronto](#-pronto)** | 19 | Nativo, feito ou testado no Thor, versão estável | Instalar e testar |
| 🟡 | **[Quase pronto](#-quase-pronto)** | 41 | Nativo e voltado ao Thor, mas em alpha, beta ou antes da 1.0 | Testar e ajudar a terminar |
| 🔵 | **[Genérico](#-genérico)** | 16 | Nativo com duas telas, mas o Thor não é o foco, ou são duas peças | Adaptar ao Thor |
| ⚪ | **[Em observação](EM_OBSERVACAO.md)** | 67 | Base incompleta ou emulador; sem pasta | Acompanhar |

**Licença:** ✅ podemos modificar e publicar, seguindo as regras dela · ⚠️ tem limites, leia antes · ⛔ peça permissão ao autor

## 🚀 Por onde começar

1. **Testar os 🟢 no Thor.** É o que confirma ou derruba a classificação.
2. **[The Legend of Zelda: Twilight Princess](<[GCN] the_legend_of_zelda_twilight_princess/README.md>)** e **[The Legend of Zelda: A Link to the Past](<[SNES] the_legend_of_zelda_a_link_to_the_past/README.md>):** maduros; talvez já rodem bem sem mudar nada.
3. **[Torchlight](<[PC] torchlight/README.md>):** a tela de baixo só mostra o minimapa; dá para acrescentar inventário e habilidades.
4. **[Paper Mario: The Thousand-Year Door](<[GCN] paper_mario_the_thousand_year_door/README.md>):** o autor tenta corrigir travamentos no Thor sem ter testado em um, e pede logs.

## 🟢 Pronto

Instale e jogue com a sua própria cópia do jogo.

| Jogo | Sistema | Como roda | Tela de baixo | Atenção | Créditos e licença | Baixar APK |
|:--|:-:|:--|:--|:--|:--|:-:|
| 📁 **[AM2R](<[PC] am2r/README.md>)** | `PC` | Port ARM64 remontado dos seus arquivos | Mapa, munição e energia | A tabela do projeto lista o Thor como testado; o Autopatcher é o legado | [PatchDev-AM2ARM](https://github.com/PatchDev-AM2ARM/AM2ARM)<br>✅ MIT | [⬇️ v1.6.4](https://github.com/PatchDev-AM2ARM/AM2ARM/releases)<br>615 MB |
| 📁 **[Balatro](<[PC] balatro/README.md>)** | `PC` | Runtime LÖVE com camada Lua | Mão, loja, pacotes e menus | Precisa da cópia Steam/Mac (versão 1.0.1o) | [rosbean](https://github.com/rosbean/balatro-dualscreen)<br>✅ GPL-3.0 | [⬇️ v1.0](https://github.com/rosbean/balatro-dualscreen/releases)<br>15 MB |
| 📁 **[Caesar III](<[PC] caesar_iii/README.md>)** | `PC` | Engine livre Augustus | Data, dinheiro, índices, minimapa e construção | — | [simonbrtrnd](https://github.com/simonbrtrnd/augustus-thor)<br>✅ AGPL-3.0 | [⬇️ caesar3-thor-1.2](https://github.com/simonbrtrnd/augustus-thor/releases)<br>29 MB |
| 📁 **[Doom (UZDoom)](<[PC] doom_uzdoom/README.md>)** | `PC` | Engine livre UZDoom | Mapa, barra de status e troca de telas | Cobre Doom, Heretic, Hexen, Strife e Chex Quest | [andreyvelsk](https://github.com/andreyvelsk/com.mobilerpgpack.phone)<br>✅ GPL-3.0 | [⬇️ 2.9.1-ds.1.0.2](https://github.com/andreyvelsk/com.mobilerpgpack.phone/releases)<br>92 MB |
| 📁 **[The Elder Scrolls III: Morrowind](<[PC] the_elder_scrolls_iii_morrowind/README.md>)** | `PC` | Engine livre OpenMW | Status, inventário, magia, diário e minimapa | Thor é o perfil padrão; Retroid é experimental | [Josh-Daniels](https://github.com/Josh-Daniels/OpenMW-DS)<br>✅ GPL-3.0 | [⬇️ v1.4.0](https://github.com/Josh-Daniels/OpenMW-DS/releases)<br>68 MB |
| 📁 **[Fallout 2](<[PC] fallout_2/README.md>)** | `PC` | Engine livre Fallout 2 CE | Mapa, inventário, Pip-Boy, diálogo e troca | O seletor de campanhas extras é experimental | [sirbilliams](https://github.com/sirbilliams/Fallout2Ce-Dualscreen-Android)<br>⚠️ Sustainable Use 1.0 | [⬇️ v2.1.1](https://github.com/sirbilliams/Fallout2Ce-Dualscreen-Android/releases)<br>12 MB |
| 📁 **[Final Fantasy IX](<[PC] final_fantasy_ix/README.md>)** | `PC` | Código do jogo (com Memoria) sobre engine própria, sem Unity | Party, local, HP inimigo, mapa-múndi e atalhos | O thor-ffix é a alternativa antiga, que depende de Proton/DroidDeck | [bhuiyah](https://github.com/bhuiyah/ff9-recomp-android)<br>✅ GPL-3.0 | [⬇️ v1.0.10](https://github.com/bhuiyah/ff9-recomp-android/releases)<br>47 MB |
| 📁 **[Final Fantasy VII](<[PC] final_fantasy_vii/README.md>)** | `PC` | Recompilação estática do .exe da Steam, feita no próprio Thor | Party, local, HP inimigo, mapa-múndi e atalhos | O modo 120 FPS é experimental | [bhuiyah](https://github.com/bhuiyah/ff7-recomp-android)<br>✅ GPL-3.0 | [⬇️ v2.0.22](https://github.com/bhuiyah/ff7-recomp-android/releases)<br>100 MB |
| 📁 **[Hollow Knight](<[PC] hollow_knight/README.md>)** | `PC` | Reconstrução Unity na mesma versão, ARM64 | HUD, mapa, inventário, amuletos e diálogos | Usa a cópia GOG/Steam 1.5.12620 | [igawa6](https://github.com/igawa6/dualsouls)<br>✅ MIT | [⬇️ 1.0.3](https://github.com/igawa6/dualsouls/releases)<br>34 MB |
| 📁 **[Hollow Knight: Silksong](<[PC] hollow_knight_silksong/README.md>)** | `PC` | Compilado para ARM64 via IL2CPP no próprio aparelho (20 a 30 min) | Mapa interativo, inventário, crests, tarefas e diário | Testado no Thor, mas o projeto também mira outros aparelhos | [jakobkhansen](https://github.com/jakobkhansen/SilksongAndroid)<br>✅ MIT | [⬇️ v2.2.0](https://github.com/jakobkhansen/SilksongAndroid/releases)<br>67 MB |
| 📁 **[Jimmy Neutron vs Jimmy Negatron](<[PC] jimmy_neutron_vs_jimmy_negatron/README.md>)** | `PC` | Reconstrução do código original em C++ | Painel companheiro | Jogável do início ao fim, segundo o autor; o APK sai marcado como pre-release | [sirbilliams](https://github.com/sirbilliams/neutron2-Android)<br>⛔ Sem licença | [⬇️ latest](https://github.com/sirbilliams/neutron2-Android/releases)<br>19 MB |
| 📁 **[The Legend of Zelda: Ocarina of Time](<[N64] the_legend_of_zelda_ocarina_of_time/README.md>)** | `N64` | Port da decompilação (Ship of Harkinian) | Rastreador de randomizer | A tela de baixo é focada em randomizer; sem licença publicada | [Dizax-git](https://github.com/Dizax-git/Shipwright-Android-Dual-Screen-Bleeding-Edge)<br>⛔ Sem licença | [⬇️ sdr-v1.0.1](https://github.com/Dizax-git/Shipwright-Android-Dual-Screen-Bleeding-Edge/releases)<br>64 MB |
| 📁 **[The Legend of Zelda: The Minish Cap](<[GBA] the_legend_of_zelda_the_minish_cap/README.md>)** | `GBA` | Port nativo da decompilação | Mapa, status das quests e inventário por toque | APK assinado em modo debug | [samyost1](https://github.com/samyost1/tmc-android)<br>✅ GPL | [⬇️ v1.2](https://github.com/samyost1/tmc-android/releases)<br>27 MB |
| 📁 **[Lightning Returns: Final Fantasy XIII](<[X360] lightning_returns_final_fantasy_xiii/README.md>)** | `X360` | Recompilação estática PowerPC para ARM64 (ReXGlue) | Schema ativo, ATB, HP e fraquezas do inimigo, mapa da área | O Thor é o aparelho de desenvolvimento do autor | [Lazaer-YZY](https://github.com/Lazaer-YZY/ff13-lr-recomp)<br>✅ GPL-3.0 | [⬇️ v1.2.6](https://github.com/Lazaer-YZY/ff13-lr-recomp/releases)<br>67 MB |
| 📁 **[NetHack](<[PC] nethack/README.md>)** | `PC` | Código-fonte oficial do NetHack | HUD e painéis configuráveis | O autor fez para o próprio Thor | [fancypantalons](https://github.com/fancypantalons/Amphitere)<br>⛔ Sem licença | [⬇️ Amphitere-5.0.0-2](https://github.com/fancypantalons/Amphitere/releases)<br>20 MB |
| 📁 **[Omori](<[PC] omori/README.md>)** | `PC` | Roda direto no Android, sem Wine, segundo o autor | Status, mapa, habilidades e mochila | Sem licença publicada | [Plus-Cloud](https://github.com/Plus-Cloud/OmoriDS)<br>⛔ Sem licença | [⬇️ v1.0.2](https://github.com/Plus-Cloud/OmoriDS/releases)<br>33 MB |
| 📁 **[Resident Evil 3 Nemesis](<[PC] resident_evil_3_nemesis/README.md>)** | `PC` | Recompilação estática do .exe GOG, feita no aparelho | Rastreador ao vivo | Projeto muito recente | [RetroWave64](https://github.com/RetroWave64/re3-recomp)<br>✅ MIT | [⬇️ v1.1.2](https://github.com/RetroWave64/re3-recomp/releases)<br>87 MB |
| 📁 **[SpongeBob Employee of the Month](<[PC] spongebob_employee_of_the_month/README.md>)** | `PC` | Reconstrução do código original | Inventário, mapa e touchpad | Cerca de 60 fps no Thor, segundo o autor | [sirbilliams](https://github.com/sirbilliams/SpongebobEOTM-Android)<br>⛔ Sem licença | [⬇️ v1.0](https://github.com/sirbilliams/SpongebobEOTM-Android/releases)<br>5 MB |
| 📁 **[WiiDS (coletânea)](<[WII] wiids_coletanea/README.md>)** | `WII` | Um app com várias recompilações e decompilações | Uma tela própria para cada jogo | Reúne Mario Kart Wii, NSMB Wii, Galaxy, Sunshine, Double Dash, Brawl, Pokémon XD/Colosseum e City Folk | [Maddex712](https://github.com/Maddex712/WiiDS)<br>✅ GPL-3.0 | [⬇️ v2.0.0](https://github.com/Maddex712/WiiDS/releases)<br>625 MB |

## 🟡 Quase pronto

Já rodam, mas ainda em desenvolvimento.

| Jogo | Sistema | Como roda | Tela de baixo | Atenção | Créditos e licença | Baixar APK |
|:--|:-:|:--|:--|:--|:--|:-:|
| 📁 **[Age of Empires II](<[PC] age_of_empires_ii/README.md>)** | `PC` | Engine livre OpenAoK | Painel de comando | As civilizações de The Conquerors não são jogáveis | [harmssi](https://github.com/harmssi/thor-aok)<br>✅ MIT | [⬇️ v0.3.0](https://github.com/harmssi/thor-aok/releases)<br>8 MB |
| 📁 **[Banjo-Kazooie](<[N64] banjo_kazooie/README.md>)** | `N64` | N64: Recompiled | Colecionáveis e porcentagem | Tela dupla experimental; testado no Thor | [AurelioB](https://github.com/AurelioB/BanjoRecomp-Android)<br>✅ GPL-3.0 | [⬇️ android-v0.1.2](https://github.com/AurelioB/BanjoRecomp-Android/releases)<br>9 MB |
| 📁 **[Bloodborne](<[PS4] bloodborne/README.md>)** | `PS4` | Código convertido para ARM64 no aparelho (cerca de 6 min no Thor) | Mapa com posição, lâmpadas e itens | O autor declara experimental; o fork emerytech é uma edição Thor | [ducvd89](https://github.com/ducvd89/Bloodborne-Android)<br>✅ GPL-2.0 | [⬇️ android-2.4.1](https://github.com/ducvd89/Bloodborne-Android/releases)<br>58 MB |
| 📁 **[Brotato](<[PC] brotato/README.md>)** | `PC` | Jogo original sobre runtime Godot 3 ARM64 | Painel de status | Versão 0.1.2 | [minic00pers](https://github.com/minic00pers/TwiceBaked)<br>✅ MIT | [⬇️ v0.1.2](https://github.com/minic00pers/TwiceBaked/releases)<br>102 MB |
| 📁 **[Command and Conquer: Generals Zero Hour](<[PC] command_and_conquer_generals_zero_hour/README.md>)** | `PC` | Port nativo do código original | Painel de comando | Alpha; campanha completa não validada | [ROM-HackZ](https://github.com/ROM-HackZ/generals-zero-hour-ayn-thor)<br>✅ GPL-3.0 (termos EA) | [⬇️ v0.1.0-alpha.8](https://github.com/ROM-HackZ/generals-zero-hour-ayn-thor/releases)<br>50 MB |
| 📁 **[Command and Conquer: Red Alert 2](<[PC] command_and_conquer_red_alert_2/README.md>)** | `PC` | Engine livre RA2 Engine | Painel de comando | A facção Yuri é beta | [harmssi](https://github.com/harmssi/thor-ra2)<br>✅ 0BSD | [⬇️ v0.4.0](https://github.com/harmssi/thor-ra2/releases)<br>9 MB |
| 📁 **[Command and Conquer: Red Alert e Tiberian Dawn](<[PC] command_and_conquer_red_alert_e_tiberian_dawn/README.md>)** | `PC` | Engine livre Vanilla Conquer | Barra de comando por toque e radar | Versão 0.5.0 | [harmssi](https://github.com/harmssi/thor-conquer)<br>✅ GPL-3.0 (termos EA) | [⬇️ v0.5.0](https://github.com/harmssi/thor-conquer/releases)<br>16 MB |
| 📁 **[Crash Team Racing](<[PS1] crash_team_racing/README.md>)** | `PS1` | Port nativo da decompilação | Mapa da pista, posições, itens e velocímetro | Versão 0.1.0 | [igawa6](https://github.com/igawa6/ctr-native-android)<br>✅ GPL-3.0 | [⬇️ v0.1.0](https://github.com/igawa6/ctr-native-android/releases)<br>8 MB |
| 📁 **[Dark Souls II: Scholar of the First Sin](<[X360] dark_souls_ii_scholar_of_the_first_sin/README.md>)** | `X360` | Recompilação estática PowerPC para ARM64 | Vida, stamina, equipamento e almas | Beta; 60 fps em 720p no Thor, segundo o autor | [Lazaer-YZY](https://github.com/Lazaer-YZY/ds2-sotfs-recomp)<br>✅ GPL-3.0 | [⬇️ v0.6.1](https://github.com/Lazaer-YZY/ds2-sotfs-recomp/releases)<br>41 MB |
| 📁 **[Diablo III](<[SWITCH] diablo_iii/README.md>)** | `SWITCH` | Código ARM64 do Switch com serviços do sistema reimplementados | Painel de toque: inventário, mapa, quests | Versão 0.1.0; testado até o Ato 1 | [harmssi](https://github.com/harmssi/thor-d3)<br>✅ MIT | [⬇️ v0.1.0](https://github.com/harmssi/thor-d3/releases)<br>13 MB |
| 📁 **[Donkey Kong 64](<[N64] donkey_kong_64/README.md>)** | `N64` | N64: Recompiled | Vida, colecionáveis e botões de golpes | Beta testada no Thor | [Bownz](https://github.com/Bownz/Donkey-Kong-64-Recompiled-Android-DS)<br>✅ GPL-3.0 | [⬇️ v0.3.1-beta](https://github.com/Bownz/Donkey-Kong-64-Recompiled-Android-DS/releases)<br>15 MB |
| 📁 **[Dragon Age: Origins](<[X360] dragon_age_origins/README.md>)** | `X360` | Recompilação estática PowerPC para ARM64 | Grupo, atalhos, quests, mapa e códice | Alpha aberta | [mabencs](https://github.com/mabencs/Dragon-Age-Origins-Recomp-Android-Duo)<br>✅ GPL-3.0 | [⬇️ v0.2.8-alpha](https://github.com/mabencs/Dragon-Age-Origins-Recomp-Android-Duo/releases)<br>73 MB |
| 📁 **[Dragon Ball Z Legacy of Goku Trilogia](<[GBA] dragon_ball_z_legacy_of_goku_trilogia/README.md>)** | `GBA` | Recompilações estáticas de GBA em um app | Inventário, mapa, missões e status | O Buu's Fury ainda é experimental; APK de debug; exige BIOS de GBA | [erpiopio](https://github.com/erpiopio/LegacyTrilogy-Thor)<br>⛔ Sem licença | [⬇️ v1.0.0](https://github.com/erpiopio/LegacyTrilogy-Thor/releases)<br>63 MB |
| 📁 **[Fallout 1](<[PC] fallout_1/README.md>)** | `PC` | Engine livre Fallout 1 CE | Mapa e painel de combate | Pre-release | [sirbilliams](https://github.com/sirbilliams/Fallout1Ce-Dualscreen-Android)<br>⚠️ Sustainable Use 1.0 | [⬇️ latest](https://github.com/sirbilliams/Fallout1Ce-Dualscreen-Android/releases)<br>3 MB |
| 📁 **[Faster Than Light](<[PC] faster_than_light/README.md>)** | `PC` | Port Android próprio | Sistemas, tripulação, armas e nave inimiga | Versão 0.24; sem licença publicada | [mrmushrooms11](https://github.com/mrmushrooms11/FTLDS)<br>⛔ Sem licença | [⬇️ v0.24](https://github.com/mrmushrooms11/FTLDS/releases)<br>10 MB |
| 📁 **[Fight Night Round 3](<[XBOX] fight_night_round_3/README.md>)** | `XBOX` | Recompilado no próprio aparelho | Relógio, vida, dano, juízes e cuidados por toque | Alpha; sem licença publicada | [Oxide-Shift](https://github.com/Oxide-Shift/FightNight3OGX)<br>⛔ Sem licença | [⬇️ v84.5.0](https://github.com/Oxide-Shift/FightNight3OGX/releases)<br>104 MB |
| 📁 **[Final Fantasy III](<[PC] final_fantasy_iii/README.md>)** | `PC` | Engine OpenFF, a partir de decompilação | Party, minimapa e menus de batalha | Android experimental, testado só no Thor | [ausnick2001](https://github.com/ausnick2001/OpenFF3-Enhanced)<br>✅ MIT | [⬇️ v1.1.1](https://github.com/ausnick2001/OpenFF3-Enhanced/releases)<br>51 MB |
| 📁 **[Final Fantasy VI](<[PC] final_fantasy_vi/README.md>)** | `PC` | Recompilação estática do FF6.exe (Steam 2015) | Party ao vivo e save states | Ainda antes da 1.0 | [GeigeeTech](https://github.com/GeigeeTech/AtmaRecomp)<br>✅ GPL-3.0 | [⬇️ v0.1.4](https://github.com/GeigeeTech/AtmaRecomp/releases)<br>123 MB |
| 📁 **[Final Fantasy VIII](<[PC] final_fantasy_viii/README.md>)** | `PC` | Recompilação estática do .exe, feita no aparelho | Party, GFs, junctions e mapa-múndi | Ainda antes da 1.0 | [bhuiyah](https://github.com/bhuiyah/ff8-recomp-android)<br>✅ GPL-3.0 | [⬇️ v0.4.16](https://github.com/bhuiyah/ff8-recomp-android/releases)<br>102 MB |
| 📁 **[GoldenEye 007](<[X360] goldeneye_007/README.md>)** | `X360` | Recompilação estática da versão XBLA | Menu de armas e munição | O autor descreve o suporte ao Thor como muito inicial | [jeffory](https://github.com/jeffory/GoldenEye-Recomp)<br>✅ Unlicense | [⬇️ v1.7.1](https://github.com/jeffory/GoldenEye-Recomp/releases)<br>33 MB |
| 📁 **[Grand Theft Auto V](<[X360] grand_theft_auto_v/README.md>)** | `X360` | Recompilação estática dos seus discos | Mapa, celular e controles | Alpha; precisa de PC Windows para montar, não há APK direto | [marcm0de](https://github.com/marcm0de/FivePocket)<br>✅ GPL-3.0 | [Montar no PC](https://github.com/marcm0de/FivePocket/releases) |
| 📁 **[Half-Life](<[PC] half_life/README.md>)** | `PC` | Engine livre Xash3D FWGS | HUD do traje HEV, armas e munição | Versão 0.2.0 | [harmssi](https://github.com/harmssi/thor-halflife)<br>✅ GPL-3.0 | [⬇️ v0.2.0](https://github.com/harmssi/thor-halflife/releases)<br>15 MB |
| 📁 **[Halo: Combat Evolved](<[XBOX] halo_combat_evolved/README.md>)** | `XBOX` | Fork do port Android OpenCE | HUD com toque, escudo, munição e radar | Release sem número de versão; sem licença publicada | [manbearpig955i](https://github.com/manbearpig955i/Halo-CE-Dual-Screen)<br>⛔ Sem licença | [⬇️ Public](https://github.com/manbearpig955i/Halo-CE-Dual-Screen/releases)<br>37 MB |
| 📁 **[Heroes of Might and Magic III](<[PC] heroes_of_might_and_magic_iii/README.md>)** | `PC` | Engine livre VCMI | Painel de toque | Versão 0.2.0 | [harmssi](https://github.com/harmssi/thor-heroes3)<br>✅ GPL-2.0 | [⬇️ v0.2.0](https://github.com/harmssi/thor-heroes3/releases)<br>36 MB |
| 📁 **[Jimmy Neutron Boy Genius](<[PC] jimmy_neutron_boy_genius/README.md>)** | `PC` | Reconstrução do código original em C++ | Painel só informativo | O README ainda fala em rc4, sem teste final no Thor, apesar da release 1.0.0 | [sirbilliams](https://github.com/sirbilliams/neutron1-Android)<br>⛔ Sem licença | [⬇️ v1.0.0](https://github.com/sirbilliams/neutron1-Android/releases)<br>18 MB |
| 📁 **[KKND2 Krossfire](<[PC] kknd2_krossfire/README.md>)** | `PC` | OpenRA com OpenKrush | Menu de construção | Sem aeronaves; balanceamento incompleto | [harmssi](https://github.com/harmssi/thor-kknd2)<br>✅ GPL-3.0 | [⬇️ v0.2.0](https://github.com/harmssi/thor-kknd2/releases)<br>15 MB |
| 📁 **[The Legend of Zelda: Tears of the Kingdom](<[SWITCH] the_legend_of_zelda_tears_of_the_kingdom/README.md>)** | `SWITCH` | Código ARM64 original preparado no aparelho; não é emulador | Status, mapa e inventário | Publicado como pre-release | [AurelioB](https://github.com/AurelioB/totk-android)<br>✅ MIT | [⬇️ v1.3.0](https://github.com/AurelioB/totk-android/releases)<br>18 MB |
| 📁 **[Metroid Prime: Hunters](<[DS] metroid_prime_hunters/README.md>)** | `DS` | Recompilação estática (ndsrecomp) | Tela de toque original | Há trechos com interpretador de reserva | [aabrole](https://github.com/aabrole/HuntersRecomp)<br>✅ GPL-3.0 | [⬇️ v0.2.5](https://github.com/aabrole/HuntersRecomp/releases)<br>102 MB |
| 📁 **[P.T. (Silent Hills)](<[PS4] pt_silent_hills/README.md>)** | `PS4` | Port nativo do PT-PC | Relógio e legendas | Experimental; feito no Thor Max | [StoneColdOS](https://github.com/StoneColdOS/pt-pc)<br>✅ MIT | [⬇️ android-v0.2.6](https://github.com/StoneColdOS/pt-pc/releases)<br>82 MB |
| 📁 **[Pokémon Emerald](<[GBA] pokemon_emerald/README.md>)** | `GBA` | Port nativo da decompilação | Batalha estilo 4ª geração, party, mochila e mapa | Ainda antes da 1.0 | [Goldoire](https://github.com/Goldoire/pokeemerald-dualscreen)<br>✅ MIT | [⬇️ v0.6.0](https://github.com/Goldoire/pokeemerald-dualscreen/releases)<br>9 MB |
| 📁 **[Pokémon Platinum](<[DS] pokemon_platinum/README.md>)** | `DS` | Port nativo da decompilação | Tela de baixo original mais painel Gear | O APK automático é pre-release | [SilasMayes](https://github.com/SilasMayes/pokeplatinum-thor)<br>⚠️ Parcial (só o código do fork) | [⬇️ thor-android-latest](https://github.com/SilasMayes/pokeplatinum-thor/releases)<br>18 MB |
| 📁 **[Pokémon Showdown](<[ANDROID] pokemon_showdown/README.md>)** | `ANDROID` | Cliente Android nativo | Golpes, party e menu | Alpha; não é recompilação | [castdrian](https://github.com/castdrian/showdown-ds)<br>✅ GPL-3.0 | [⬇️ v0.1.2-alpha.41](https://github.com/castdrian/showdown-ds/releases)<br>6 MB |
| 📁 **[Ratchet and Clank](<[PS2] ratchet_and_clank/README.md>)** | `PS2` | Reescrita nativa (ReRAC) | Mapas, menus, armas e seleção rápida | Beta; Thor é o único aparelho testado. O GAFT o lista como emulador, mas o ReRAC é reescrita | [HighDrexler](https://github.com/HighDrexler/rerac-Android-APK-and-Ayn-Thor-Dual-Screen-Mod-Beta-)<br>✅ ISC | [⬇️ v1.1](https://github.com/HighDrexler/rerac-Android-APK-and-Ayn-Thor-Dual-Screen-Mod-Beta-/releases)<br>243 MB |
| 📁 **[Road Trip Adventure](<[PS2] road_trip_adventure/README.md>)** | `PS2` | Recompilação estática, montada no aparelho | Mapa, caderno, rádio e tempos de volta | Desenvolvido no Thor | [silentsudin](https://github.com/silentsudin/RoadTripAdventure-recomp)<br>✅ GPL-3.0 | [⬇️ v0.2.3](https://github.com/silentsudin/RoadTripAdventure-recomp/releases)<br>50 MB |
| 📁 **[Selaco](<[PC] selaco/README.md>)** | `PC` | Engine GZDoom modificada | Códice, objetivos e estatísticas | Versão 0.4.0; testado no Thor | [danillogical](https://github.com/danillogical/GZSelaco-android)<br>✅ GPL-3.0 | [⬇️ v0.4.0](https://github.com/danillogical/GZSelaco-android/releases)<br>12 MB |
| 📁 **[Stardew Valley](<[PC] stardew_valley/README.md>)** | `PC` | Launcher nativo (Cinderbox) mais mod SMAPI | Inventário, hoje, presentes e criação | São duas peças: APK e mod | [Ekyso](https://github.com/Ekyso/Cinderbox)<br>✅ MIT | [⬇️ 0.8.1](https://github.com/Ekyso/Cinderbox/releases)<br>61 MB |
| 📁 **[Super Smash Bros. Brawl](<[WII] super_smash_bros_brawl/README.md>)** | `WII` | Recompilação estática (WiiCompiled), montada no aparelho | HUD da luta | Em andamento; também existe dentro do WiiDS | [RenaeTheRaven](https://github.com/RenaeTheRaven/BrawlRecompiled-Android)<br>⛔ Sem licença | [⬇️ builder-v0.5.9](https://github.com/RenaeTheRaven/BrawlRecompiled-Android/releases)<br>89 MB |
| 📁 **[Theme Hospital](<[PC] theme_hospital/README.md>)** | `PC` | Engine livre CorsixTH | Construção, equipe e finanças | Release sem número de versão | [mrmushrooms11](https://github.com/mrmushrooms11/themehospitalthor)<br>✅ GPL | [⬇️ themehospitalthor](https://github.com/mrmushrooms11/themehospitalthor/releases)<br>34 MB |
| 📁 **[Tomb Raider I-III Remastered](<[PC] tomb_raider_i_iii_remastered/README.md>)** | `PC` | Binários x86-64 traduzidos para ARM64 uma única vez | Status, inventário 3D, mapa e saves | Só a build Steam 25209630; sem licença publicada | [NiceKaleido](https://github.com/NiceKaleido/Thor-Raider-1-3)<br>⛔ Sem licença | [⬇️ v0.3.0](https://github.com/NiceKaleido/Thor-Raider-1-3/releases)<br>107 MB |
| 📁 **[Tomba! 2](<[PS1] tomba_2/README.md>)** | `PS1` | Recompilação estática | Itens, eventos, status e guia | Jogável de ponta a ponta, mas ainda preview, segundo o autor | [igawa6](https://github.com/igawa6/Tomba2RecompDS)<br>⚠️ PolyForm NC 1.0 | [⬇️ v0.1.0](https://github.com/igawa6/Tomba2RecompDS/releases)<br>117 MB |
| 📁 **[Wildermyth](<[PC] wildermyth/README.md>)** | `PC` | Jogo Java sobre runtime Java embutido | Ficha do herói, mapa e ameaças | Versão 0.9.7 | [hung-eggie-do-covergo](https://github.com/hung-eggie-do-covergo/wildermyth-android)<br>✅ MIT | [⬇️ v0.9.7](https://github.com/hung-eggie-do-covergo/wildermyth-android/releases)<br>150 MB |

## 🔵 Genérico

Funcionam em vários aparelhos de duas telas e precisam de adaptação ao Thor.

| Jogo | Sistema | Como roda | Tela de baixo | Atenção | Créditos e licença | Baixar APK |
|:--|:-:|:--|:--|:--|:--|:-:|
| 📁 **[Castlevania: Symphony of the Night](<[PS1] castlevania_symphony_of_the_night/README.md>)** | `PS1` | Recompilação estática (RecompOne) | Mapa, equipamento e relíquias | Experimental; sem licença publicada | [pettersdark](https://github.com/pettersdark/SymphonyRecomp-DUAL)<br>⛔ Sem licença | [⬇️ v0.22](https://github.com/pettersdark/SymphonyRecomp-DUAL/releases)<br>42 MB |
| 📁 **[Chrono Trigger](<[ANDROID] chrono_trigger/README.md>)** | `ANDROID` | Jogo oficial da Play Store com app hospedeiro | Mapa, party e menu de batalha | Exige o jogo oficial instalado | [kalenjohnson](https://github.com/kalenjohnson/chrono-duo)<br>✅ MIT | [⬇️ v0.8](https://github.com/kalenjohnson/chrono-duo/releases)<br>2 MB |
| 📁 **[FusionFall](<[PC] fusionfall/README.md>)** | `PC` | Cliente refeito em Unity | Mapa, nanos, missões e e-mail | Multi-aparelho | [rsigristc](https://github.com/rsigristc/OpenFusion-Pocket)<br>✅ MIT | [⬇️ v3.1](https://github.com/rsigristc/OpenFusion-Pocket/releases)<br>112 MB |
| 📁 **[GTA San Andreas](<[ANDROID] gta_san_andreas/README.md>)** | `ANDROID` | Jogo oficial Android (32 bits) com mod e app | Mapa, vida, dinheiro e armas | São duas peças; testado só no Thor Max | [Gamersmood](https://github.com/Gamersmood/SA-Companion)<br>⛔ Sem licença | [⬇️ v1.0.0](https://github.com/Gamersmood/SA-Companion/releases)<br>6 MB |
| 📁 **[Harvest Moon 64](<[N64] harvest_moon_64/README.md>)** | `N64` | N64: Recompiled | Relógio, calendário, dinheiro e ferramentas | — | [igawa6](https://github.com/igawa6/HarvestMoon64Recomp)<br>✅ GPL-3.0 | [⬇️ v0.2.0](https://github.com/igawa6/HarvestMoon64Recomp/releases)<br>7 MB |
| 📁 **[The Legend of Zelda: A Link to the Past](<[SNES] the_legend_of_zelda_a_link_to_the_past/README.md>)** | `SNES` | Reimplementação em C (zelda3) | Mapa, masmorras e inventário por toque | Maduro. O Moon Pearl é outro port, sem segunda tela documentada | [samyost1](https://github.com/samyost1/zelda3-android)<br>⛔ Sem licença | [⬇️ v2.0](https://github.com/samyost1/zelda3-android/releases)<br>10 MB |
| 📁 **[The Legend of Zelda: Oracle of Ages e Seasons](<[GBC] the_legend_of_zelda_oracle_of_ages_e_seasons/README.md>)** | `GBC` | Código C reconstruído, com um núcleo de Game Boy ainda presente | Mapas, inventário e guia | Maduro; a documentação de tela dupla fala do Retroid | [kirby-letsgo](https://github.com/kirby-letsgo/oracles-decomp)<br>✅ GPL-3.0 | [⬇️ v1.0.15](https://github.com/kirby-letsgo/oracles-decomp/releases)<br>27 MB |
| 📁 **[The Legend of Zelda: The Wind Waker HD](<[WIIU] the_legend_of_zelda_the_wind_waker_hd/README.md>)** | `WIIU` | Recompilação estática PowerPC para ARM64 | Tela do GamePad ajustada ao painel | Já corrige a proporção do Thor; perto da 1.0 | [GreenNaugahyde](https://github.com/GreenNaugahyde/ZeldaWWHDRecompAndroid)<br>✅ MPL-2.0 | [⬇️ v0.9.9f](https://github.com/GreenNaugahyde/ZeldaWWHDRecompAndroid/releases)<br>76 MB |
| 📁 **[The Legend of Zelda: Twilight Princess](<[GCN] the_legend_of_zelda_twilight_princess/README.md>)** | `GCN` | Port nativo da decompilação (Dusklight) | Mapas, inventário e coleção estilo Wii U | Maduro; cita o Thor só como exemplo | [igawa6](https://github.com/igawa6/dusklight)<br>✅ CC0-1.0 | [⬇️ v2.0.3-ds-3.0.3](https://github.com/igawa6/dusklight/releases)<br>62 MB |
| 📁 **[Might and Magic VII](<[PC] might_and_magic_vii/README.md>)** | `PC` | Engine livre OpenEnroth | Painéis do jogo | Testado no Retroid Pocket Duo, não no Thor | [yakalmighty](https://github.com/yakalmighty/Might-and-Magic-7-Duo)<br>✅ LGPL-3.0 | [⬇️ v0.2.6](https://github.com/yakalmighty/Might-and-Magic-7-Duo/releases)<br>17 MB |
| 📁 **[Minecraft](<[PC] minecraft/README.md>)** | `PC` | Reescrita em Rust do cliente Java | Minimapa, inventário e criação | Focado no Retroid Pocket Duo; o próprio README trata o Thor como parcial | [NaiSenshin](https://github.com/NaiSenshin/ShulkDS)<br>✅ MIT + LGPL-3.0 | [⬇️ v1.0.7](https://github.com/NaiSenshin/ShulkDS/releases)<br>39 MB |
| 📁 **[Paper Mario: The Thousand-Year Door](<[GCN] paper_mario_the_thousand_year_door/README.md>)** | `GCN` | Port da decompilação | Menus completos do jogo | As correções para travamentos no Thor não foram testadas em um Thor pelo autor | [LLCOOLT](https://github.com/LLCOOLT/paper-cut)<br>✅ MIT | [⬇️ v0.6.0](https://github.com/LLCOOLT/paper-cut/releases)<br>108 MB |
| 📁 **[Pokémon (gerações 1 a 3)](<[GB] pokemon_gen_1_a_3/README.md>)** | `GB` | Recriação nativa em LÖVE/Lua | Mapa, Pokédex e batalha por toque (mod Kanto Gear) | São duas peças: APK e mod | [bryanthaboi](https://github.com/bryanthaboi/gen1recomp)<br>✅ GPL | [⬇️ v0.4.9](https://github.com/bryanthaboi/gen1recomp/releases)<br>44 MB |
| 📁 **[Tactics Ogre: The Knight of Lodis](<[GBA] tactics_ogre_the_knight_of_lodis/README.md>)** | `GBA` | Recompilação estática (gbarecomp) | Unidade, atributos e inventário | — | [lucdubois](https://github.com/lucdubois/KnightOfLodisRecomp)<br>⚠️ PolyForm NC 1.0 | [⬇️ v1.3](https://github.com/lucdubois/KnightOfLodisRecomp/releases)<br>104 MB |
| 📁 **[Terraria](<[ANDROID] terraria/README.md>)** | `ANDROID` | Jogo oficial Android com mod e app | Inventário, criação e mapa | Depende do carregador pago TL Pro | [Skifchara](https://github.com/Skifchara/terraria-dualscreen-companion)<br>✅ MIT | [⬇️ v1.0.9](https://github.com/Skifchara/terraria-dualscreen-companion/releases)<br>0 MB |
| 📁 **[Torchlight](<[PC] torchlight/README.md>)** | `PC` | Engine reconstruída sobre OGRE | Só o minimapa | Bom candidato a ganhar inventário e habilidades | [GreenSwampDweller](https://github.com/GreenSwampDweller/torchlight-rekindled)<br>✅ GPL-3.0 | [⬇️ 1.2.0](https://github.com/GreenSwampDweller/torchlight-rekindled/releases)<br>6 MB |

## 📂 Por sistema

| Sistema | Qtd. | Jogos |
|:--|:-:|:--|
| **PC**<br>`PC` | 38 | 🟡 [Age of Empires II](<[PC] age_of_empires_ii/README.md>) · 🟢 [AM2R](<[PC] am2r/README.md>) · 🟢 [Balatro](<[PC] balatro/README.md>) · 🟡 [Brotato](<[PC] brotato/README.md>) · 🟢 [Caesar III](<[PC] caesar_iii/README.md>) · 🟡 [Command and Conquer: Generals Zero Hour](<[PC] command_and_conquer_generals_zero_hour/README.md>) · 🟡 [Command and Conquer: Red Alert 2](<[PC] command_and_conquer_red_alert_2/README.md>) · 🟡 [Command and Conquer: Red Alert e Tiberian Dawn](<[PC] command_and_conquer_red_alert_e_tiberian_dawn/README.md>) · 🟢 [Doom (UZDoom)](<[PC] doom_uzdoom/README.md>) · 🟢 [The Elder Scrolls III: Morrowind](<[PC] the_elder_scrolls_iii_morrowind/README.md>) · 🟡 [Fallout 1](<[PC] fallout_1/README.md>) · 🟢 [Fallout 2](<[PC] fallout_2/README.md>) · 🟡 [Faster Than Light](<[PC] faster_than_light/README.md>) · 🟡 [Final Fantasy III](<[PC] final_fantasy_iii/README.md>) · 🟢 [Final Fantasy IX](<[PC] final_fantasy_ix/README.md>) · 🟡 [Final Fantasy VI](<[PC] final_fantasy_vi/README.md>) · 🟢 [Final Fantasy VII](<[PC] final_fantasy_vii/README.md>) · 🟡 [Final Fantasy VIII](<[PC] final_fantasy_viii/README.md>) · 🔵 [FusionFall](<[PC] fusionfall/README.md>) · 🟡 [Half-Life](<[PC] half_life/README.md>) · 🟡 [Heroes of Might and Magic III](<[PC] heroes_of_might_and_magic_iii/README.md>) · 🟢 [Hollow Knight](<[PC] hollow_knight/README.md>) · 🟢 [Hollow Knight: Silksong](<[PC] hollow_knight_silksong/README.md>) · 🟡 [Jimmy Neutron Boy Genius](<[PC] jimmy_neutron_boy_genius/README.md>) · 🟢 [Jimmy Neutron vs Jimmy Negatron](<[PC] jimmy_neutron_vs_jimmy_negatron/README.md>) · 🟡 [KKND2 Krossfire](<[PC] kknd2_krossfire/README.md>) · 🔵 [Might and Magic VII](<[PC] might_and_magic_vii/README.md>) · 🔵 [Minecraft](<[PC] minecraft/README.md>) · 🟢 [NetHack](<[PC] nethack/README.md>) · 🟢 [Omori](<[PC] omori/README.md>) · 🟢 [Resident Evil 3 Nemesis](<[PC] resident_evil_3_nemesis/README.md>) · 🟡 [Selaco](<[PC] selaco/README.md>) · 🟢 [SpongeBob Employee of the Month](<[PC] spongebob_employee_of_the_month/README.md>) · 🟡 [Stardew Valley](<[PC] stardew_valley/README.md>) · 🟡 [Theme Hospital](<[PC] theme_hospital/README.md>) · 🟡 [Tomb Raider I-III Remastered](<[PC] tomb_raider_i_iii_remastered/README.md>) · 🔵 [Torchlight](<[PC] torchlight/README.md>) · 🟡 [Wildermyth](<[PC] wildermyth/README.md>) |
| **Nintendo Switch**<br>`SWITCH` | 2 | 🟡 [Diablo III](<[SWITCH] diablo_iii/README.md>) · 🟡 [The Legend of Zelda: Tears of the Kingdom](<[SWITCH] the_legend_of_zelda_tears_of_the_kingdom/README.md>) |
| **Wii U**<br>`WIIU` | 1 | 🔵 [The Legend of Zelda: The Wind Waker HD](<[WIIU] the_legend_of_zelda_the_wind_waker_hd/README.md>) |
| **Wii**<br>`WII` | 2 | 🟡 [Super Smash Bros. Brawl](<[WII] super_smash_bros_brawl/README.md>) · 🟢 [WiiDS (coletânea)](<[WII] wiids_coletanea/README.md>) |
| **GameCube**<br>`GCN` | 2 | 🔵 [The Legend of Zelda: Twilight Princess](<[GCN] the_legend_of_zelda_twilight_princess/README.md>) · 🔵 [Paper Mario: The Thousand-Year Door](<[GCN] paper_mario_the_thousand_year_door/README.md>) |
| **Nintendo 64**<br>`N64` | 4 | 🟡 [Banjo-Kazooie](<[N64] banjo_kazooie/README.md>) · 🟡 [Donkey Kong 64](<[N64] donkey_kong_64/README.md>) · 🔵 [Harvest Moon 64](<[N64] harvest_moon_64/README.md>) · 🟢 [The Legend of Zelda: Ocarina of Time](<[N64] the_legend_of_zelda_ocarina_of_time/README.md>) |
| **Super Nintendo**<br>`SNES` | 1 | 🔵 [The Legend of Zelda: A Link to the Past](<[SNES] the_legend_of_zelda_a_link_to_the_past/README.md>) |
| **Nintendo DS**<br>`DS` | 2 | 🟡 [Metroid Prime: Hunters](<[DS] metroid_prime_hunters/README.md>) · 🟡 [Pokémon Platinum](<[DS] pokemon_platinum/README.md>) |
| **Game Boy Advance**<br>`GBA` | 4 | 🟡 [Dragon Ball Z Legacy of Goku Trilogia](<[GBA] dragon_ball_z_legacy_of_goku_trilogia/README.md>) · 🟢 [The Legend of Zelda: The Minish Cap](<[GBA] the_legend_of_zelda_the_minish_cap/README.md>) · 🟡 [Pokémon Emerald](<[GBA] pokemon_emerald/README.md>) · 🔵 [Tactics Ogre: The Knight of Lodis](<[GBA] tactics_ogre_the_knight_of_lodis/README.md>) |
| **Game Boy Color**<br>`GBC` | 1 | 🔵 [The Legend of Zelda: Oracle of Ages e Seasons](<[GBC] the_legend_of_zelda_oracle_of_ages_e_seasons/README.md>) |
| **Game Boy**<br>`GB` | 1 | 🔵 [Pokémon (gerações 1 a 3)](<[GB] pokemon_gen_1_a_3/README.md>) |
| **PlayStation**<br>`PS1` | 3 | 🔵 [Castlevania: Symphony of the Night](<[PS1] castlevania_symphony_of_the_night/README.md>) · 🟡 [Crash Team Racing](<[PS1] crash_team_racing/README.md>) · 🟡 [Tomba! 2](<[PS1] tomba_2/README.md>) |
| **PlayStation 2**<br>`PS2` | 2 | 🟡 [Ratchet and Clank](<[PS2] ratchet_and_clank/README.md>) · 🟡 [Road Trip Adventure](<[PS2] road_trip_adventure/README.md>) |
| **PlayStation 4**<br>`PS4` | 2 | 🟡 [Bloodborne](<[PS4] bloodborne/README.md>) · 🟡 [P.T. (Silent Hills)](<[PS4] pt_silent_hills/README.md>) |
| **Xbox 360**<br>`X360` | 5 | 🟡 [Dark Souls II: Scholar of the First Sin](<[X360] dark_souls_ii_scholar_of_the_first_sin/README.md>) · 🟡 [Dragon Age: Origins](<[X360] dragon_age_origins/README.md>) · 🟡 [GoldenEye 007](<[X360] goldeneye_007/README.md>) · 🟡 [Grand Theft Auto V](<[X360] grand_theft_auto_v/README.md>) · 🟢 [Lightning Returns: Final Fantasy XIII](<[X360] lightning_returns_final_fantasy_xiii/README.md>) |
| **Xbox**<br>`XBOX` | 2 | 🟡 [Fight Night Round 3](<[XBOX] fight_night_round_3/README.md>) · 🟡 [Halo: Combat Evolved](<[XBOX] halo_combat_evolved/README.md>) |
| **Android**<br>`ANDROID` | 4 | 🔵 [Chrono Trigger](<[ANDROID] chrono_trigger/README.md>) · 🔵 [GTA San Andreas](<[ANDROID] gta_san_andreas/README.md>) · 🟡 [Pokémon Showdown](<[ANDROID] pokemon_showdown/README.md>) · 🔵 [Terraria](<[ANDROID] terraria/README.md>) |

## 🔁 Já dá para largar o emulador

| Se você joga em | Use o nativo |
|---|---|
| Tears of the Kingdom no Eden | [The Legend of Zelda: Tears of the Kingdom](<[SWITCH] the_legend_of_zelda_tears_of_the_kingdom/README.md>) |
| Diablo III no Eden | [Diablo III](<[SWITCH] diablo_iii/README.md>) |
| Wind Waker HD no Cemu | [The Legend of Zelda: The Wind Waker HD](<[WIIU] the_legend_of_zelda_the_wind_waker_hd/README.md>) |
| Twilight Princess HD no Cemu | [The Legend of Zelda: Twilight Princess](<[GCN] the_legend_of_zelda_twilight_princess/README.md>) (versão GameCube) |
| Final Fantasy IX no DroidDeck | [Final Fantasy IX](<[PC] final_fantasy_ix/README.md>) |
| Minish Cap em emulador de GBA | [The Legend of Zelda: The Minish Cap](<[GBA] the_legend_of_zelda_the_minish_cap/README.md>) |
| Pokémon Emerald em emulador de GBA | [Pokémon Emerald](<[GBA] pokemon_emerald/README.md>) |
| Mario Kart Wii no Dolphin | [WiiDS (coletânea)](<[WII] wiids_coletanea/README.md>) |

## 🧩 Base técnica

Tudo o que é preciso para criar novos ports fica em [_BASE](_BASE/README.md).

| Guia | Conteúdo |
|:--|:--|
| [1. O hardware do Thor](_BASE/01_hardware_thor.md) | Telas, chip e limites |
| [2. Métodos de recompilação](_BASE/02_metodos_de_recompilacao.md) | Ferramentas por console e como escolher um jogo |
| [3. Do jogo ao APK](_BASE/03_port_android.md) | Passo a passo e armadilhas conhecidas |
| [4. Duas telas](_BASE/04_duas_telas.md) | Arquitetura e as 12 regras |
| [5. Mecânicas da tela de baixo](_BASE/05_mecanicas.md) | O que mostrar em cada gênero |
| [6. Testes e depuração](_BASE/06_testes.md) | Checklist e comandos |
| [7. Licenças e créditos](_BASE/07_licencas.md) | O que podemos publicar |
| [Modelo de duas telas](_BASE/modelo_duas_telas/README.md) | Código reutilizável |
| [Modelo de jogo novo](_BASE/modelo_jogo_novo/README.md) | Ficha e plano de port em branco |

## 🛠️ Código dos jogos

Este repositório guarda só o que é nosso. O código dos autores é baixado quando você precisa, na versão exata registrada no `ORIGEM.md` de cada jogo.

| Passo | Comando |
|:--|:--|
| 1. Baixar o código de um jogo | `./baixar.sh "[PC] balatro"` |
| 2. Copiar para uma pasta onde dá para compilar | `./_BASE/preparar_build.sh "[PC] balatro"` |
| 3. Guardar o que você mudou em `fonte/` | `./salvar.sh "[PC] balatro"` |

O passo 3 grava só a diferença, em `alteracoes/`, e o passo 1 a reaplica em outro computador. Faça as mudanças na pasta `fonte/` do jogo, não na cópia de compilação. Sem nome de jogo, `./baixar.sh` lista todos. Precisa de Git e Python 3; testado no macOS.

| | Código | Jogos |
|:-:|:--|:-:|
| 🟢 | Disponível | 70 |
| 🟠 | Parcial: [Stardew Valley](<[PC] stardew_valley/README.md>), [Hollow Knight](<[PC] hollow_knight/README.md>), [Ratchet](<[PS2] ratchet_and_clank/README.md>), [Dragon Ball Z](<[GBA] dragon_ball_z_legacy_of_goku_trilogia/README.md>), [Metroid Prime: Hunters](<[DS] metroid_prime_hunters/README.md>) | 5 |
| 🔴 | Não publicado: [Halo](<[XBOX] halo_combat_evolved/README.md>) | 1 |

**Nada foi compilado ainda.**

As pastas `fonte*` ficam fora do git: são grandes, algumas não têm licença e outras trazem gráficos e sons dos jogos originais.

## 💾 Quanto pesa

| O quê | Tamanho |
|:--|--:|
| Este repositório | **cerca de 1 MB** |
| APKs dos 19 prontos | 2,0 GB |
| APKs dos 76 jogos | 4,7 GB |
| Código-fonte enxuto dos 75 jogos, baixado à parte | **4,9 GB** (5,8 GB no disco) |

Não inclui os arquivos dos jogos (Lightning Returns, por exemplo, ocupa 7 GB) nem o Android SDK e os pacotes que o Gradle baixa ao compilar. Os APKs **não devem entrar no git**: 15 deles têm 100 MB ou mais, e o GitHub recusa arquivos acima desse limite. O lugar certo é a aba *Releases*.

## ⚙️ Como o acervo funciona

**Pastas:** `[PLATAFORMA] nome_do_jogo`. A plataforma é a da versão usada no port, então Final Fantasy VII fica em `[PC]`. Siglas menos óbvias: `GCN` é GameCube, `X360` é Xbox 360 e `ANDROID` é jogo que já nasceu no Android.

**Jogo novo:** só entra com pasta se for 🟢, 🟡 ou 🔵; os demais vão para [Em observação](EM_OBSERVACAO.md). Copie o [modelo](_BASE/modelo_jogo_novo/README.md), preencha e adicione o jogo à tabela acima.

**Para um jogo virar 🟢 no nosso acervo:**

- [ ] Instala como um único APK, sem outro app
- [ ] Não tem emulador nem camada Windows
- [ ] Usa a tela de baixo (1240×1080), com toque
- [ ] Funciona com os controles do Thor
- [ ] Foi testado por nós em um Thor

**Créditos e licenças:** toda ficha aponta para o projeto original. Dos 76 nativos, **15 não têm licença detectada**: podemos estudar e usar, mas é preciso pedir ao autor antes de publicar uma versão nossa.

**Arquivos de jogos:** ROMs, ISOs, BIOS e executáveis nunca entram aqui. O `.gitignore` barra os formatos mais comuns.

## 🙏 Fontes

- [codm2000/Dual-Screen-Games](https://github.com/codm2000/Dual-Screen-Games)
- [GAFT: Games & Apps for Thor](https://andreyvelsk.github.io/GAFT/)
- [List of AYN Thor games that uses the second screen](https://docs.google.com/document/d/19OS05pruDg48gjs6gFfjiJOAYaWHz3KIMs7pQHLS094/edit)
- Repositório de cada projeto, consultado em 07/12/2026
