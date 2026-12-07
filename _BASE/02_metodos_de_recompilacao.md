# 2. Métodos de recompilação

[← Base técnica](README.md)

## Os quatro caminhos

| Método | Como funciona | Vantagem | Desvantagem | Exemplo no acervo |
|---|---|---|---|---|
| **Engine livre** | Alguém reescreveu o motor; usamos os dados do jogo | O mais fácil e estável | Só existe para alguns jogos | [Morrowind](<../[PC] the_elder_scrolls_iii_morrowind/README.md>) |
| **Decompilação** | O código-fonte foi reconstruído à mão | Dá para mudar tudo; nomes legíveis | Leva anos se não existir | [The Minish Cap](<../[GBA] the_legend_of_zelda_the_minish_cap/README.md>) |
| **Recompilação estática** | Uma ferramenta traduz o executável para C/C++ e compila em ARM64 | Não precisa entender o jogo inteiro | Código ilegível; exige um runtime do console | [Final Fantasy VII](<../[PC] final_fantasy_vii/README.md>) |
| **Código original adaptado** | O jogo já é ARM64 (Switch); reimplementa-se o sistema | Desempenho alto | Difícil; um jogo por vez | [Tears of the Kingdom](<../[SWITCH] the_legend_of_zelda_tears_of_the_kingdom/README.md>) |

**Emulador não entra.** Se o código original é interpretado ou traduzido enquanto o jogo roda (FEX, Box64, núcleos de emulador), o jogo vai para [Em observação](../EM_OBSERVACAO.md).

## Ferramentas por plataforma

| Plataforma | Ferramenta | Licença | Maturidade | Usada por |
|---|---|---|---|---|
| **N64** | [N64Recomp](https://github.com/N64Recomp/N64Recomp) + [N64ModernRuntime](https://github.com/N64Recomp/N64ModernRuntime) + [RT64](https://github.com/rt64/rt64) | MIT / GPL-3.0 / MIT | ⭐⭐⭐ | [Banjo](<../[N64] banjo_kazooie/README.md>), [DK64](<../[N64] donkey_kong_64/README.md>), [Harvest Moon 64](<../[N64] harvest_moon_64/README.md>) |
| **X360** | [ReXGlue SDK](https://github.com/rexglue/rexglue-sdk) | Própria, leia | ⭐⭐⭐ | [Lightning Returns](<../[X360] lightning_returns_final_fantasy_xiii/README.md>), [GoldenEye](<../[X360] goldeneye_007/README.md>) |
| **X360** | [XenonRecomp](https://github.com/hedge-dev/XenonRecomp) | MIT | ⭐⭐⭐ | Referência |
| **WII** | [Wiicompiled](https://github.com/patchzyy/Wiicompiled) | GPL-3.0 | ⭐⭐⭐ | [Smash Brawl](<../[WII] super_smash_bros_brawl/README.md>), [WiiDS](<../[WII] wiids_coletanea/README.md>) |
| **GCN / WII** | [Aurora](https://github.com/encounter/aurora), para decompilações | MIT | ⭐⭐⭐ | [Paper Mario TTYD](<../[GCN] paper_mario_the_thousand_year_door/README.md>) |
| **PC 32 bits** | [pcrecomp](https://github.com/sp00nznet/pcrecomp) | MIT | ⭐⭐ | [FF VII](<../[PC] final_fantasy_vii/README.md>), [Resident Evil 3](<../[PC] resident_evil_3_nemesis/README.md>) |
| **PS1** | [RecompOne](https://github.com/BlackLabelHQ/RecompOne) | MIT | ⭐⭐ | [Symphony of the Night](<../[PS1] castlevania_symphony_of_the_night/README.md>) |
| **PS1** | [psxrecomp](https://github.com/RetroPortingToolKit/psxrecomp) | Própria, leia | ⭐⭐ | [Tomba! 2](<../[PS1] tomba_2/README.md>) |
| **PS2** | [PS2Recomp](https://github.com/ran-j/PS2Recomp) | GPL-3.0 | ⭐⭐ | [Road Trip](<../[PS2] road_trip_adventure/README.md>), por um fork |
| **GBA** | [gbarecomp](https://github.com/mstan/gbarecomp) | Própria, leia | ⭐⭐ | [Knight of Lodis](<../[GBA] tactics_ogre_the_knight_of_lodis/README.md>), [DBZ](<../[GBA] dragon_ball_z_legacy_of_goku_trilogia/README.md>) |
| **PS3** | [ps3recomp](https://github.com/sp00nznet/ps3recomp) | MIT | ⭐ | Ratchet: A Crack in Time, em observação |
| **XBOX** | [xboxrecomp](https://github.com/sp00nznet/xboxrecomp) | MIT | ⭐ | Mira Windows; o Android seria trabalho nosso |
| **DS** | [ndsrecomp](https://github.com/RetroPortingToolKit/ndsrecomp) | Própria, leia | ⭐ pré-alpha | [Metroid Prime Hunters](<../[DS] metroid_prime_hunters/README.md>) |
| **SWITCH, PS4, WIIU** | Sem ferramenta geral; um projeto por jogo | — | — | Veja as pastas do acervo |

A maturidade é avaliação nossa: ⭐⭐⭐ tem vários jogos prontos, ⭐⭐ já produziu ports jogáveis, ⭐ está no começo.

**Ajuda em decompilações:** [splat](https://github.com/ethteck/splat) separa o binário, [m2c](https://github.com/matt-kempster/m2c) converte assembly em C, [objdiff](https://github.com/encounter/objdiff) compara o resultado e [decomp-toolkit](https://github.com/encounter/decomp-toolkit) cuida de GameCube e Wii.

## Vale a pena portar?

Some os pontos. **7 ou mais: bom candidato. 4 a 6: estudar. Abaixo disso: observação.** A escala é nossa, para comparar jogos entre si.

| Critério | Pontos |
|---|---|
| Já existe port nativo para PC ou Android | 4 |
| Existe decompilação completa ou engine livre | 3 |
| Existe recompilador ⭐⭐⭐ / ⭐⭐ / ⭐ | 3 / 2 / 1 |
| Já há alguém lendo a memória do jogo (mapa, vida) | 2 |
| O jogo tem mapa, inventário ou menus usados o tempo todo | 2 |
| A licença permite publicar | 2 |
| O jogo é 3D pesado (PS3, X360, Switch, PS4) | −2 |

## Primeiros candidatos

| Jogo | Por quê | Comece por |
|---|---|---|
| [Torchlight](<../[PC] torchlight/README.md>) | Já roda nativo, é GPL-3.0 e só tem minimapa | Guia 4 |
| Harvest Moon: Magical Melody | Já tem APK e é GPL-3.0; falta a segunda tela | Guia 4 |
| Super Metroid | Reimplementação MIT em C: [snesrev/sm](https://github.com/snesrev/sm) | Guia 3 |
