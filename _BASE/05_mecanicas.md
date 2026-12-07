# 5. Mecânicas da tela de baixo

[← Base técnica](README.md)

## Por tipo de jogo

| Gênero | Mostrar sempre | Ações por toque | Inspire-se em |
|---|---|---|---|
| **Aventura / Zelda** | Mapa, corações, itens | Equipar item, marcar mapa | [Minish Cap](<../[GBA] the_legend_of_zelda_the_minish_cap/README.md>), [Twilight Princess](<../[GCN] the_legend_of_zelda_twilight_princess/README.md>) |
| **RPG por turnos** | Grupo, HP/MP, mapa | Menus, velocidade, trocar membro | [FF VII](<../[PC] final_fantasy_vii/README.md>), [Pokémon Emerald](<../[GBA] pokemon_emerald/README.md>) |
| **RPG de ação** | Vida, equipamento, atalhos | Poções, armas, mapa | [Dark Souls II](<../[X360] dark_souls_ii_scholar_of_the_first_sin/README.md>), [Dragon Age](<../[X360] dragon_age_origins/README.md>) |
| **RPG ocidental** | Mapa, inventário, diário | Usar, equipar, ler | [Morrowind](<../[PC] the_elder_scrolls_iii_morrowind/README.md>), [Fallout 2](<../[PC] fallout_2/README.md>) |
| **Metroidvania** | Mapa explorado, itens, % | Marcar o mapa, trocar amuleto | [Hollow Knight](<../[PC] hollow_knight/README.md>), [Symphony](<../[PS1] castlevania_symphony_of_the_night/README.md>) |
| **Plataforma 3D** | Coletáveis, vidas, % | Golpes especiais | [Banjo](<../[N64] banjo_kazooie/README.md>), [DK64](<../[N64] donkey_kong_64/README.md>) |
| **Corrida** | Pista, posições, velocímetro | Quase nada: as mãos estão ocupadas | [Crash Team Racing](<../[PS1] crash_team_racing/README.md>) |
| **Tiro** | Munição, radar, vida | Trocar arma, salvar rápido | [Half-Life](<../[PC] half_life/README.md>), [Halo](<../[XBOX] halo_combat_evolved/README.md>) |
| **Luta** | Placar, dano, tempo | Entre rounds | [Smash Brawl](<../[WII] super_smash_bros_brawl/README.md>), [Fight Night](<../[XBOX] fight_night_round_3/README.md>) |
| **Estratégia** | Minimapa, recursos, construção | **Painel de comando completo** | [Red Alert](<../[PC] command_and_conquer_red_alert_e_tiberian_dawn/README.md>), [Age of Empires II](<../[PC] age_of_empires_ii/README.md>) |
| **Gestão / fazenda** | Calendário, dinheiro, tarefas | Construir, organizar | [Harvest Moon 64](<../[N64] harvest_moon_64/README.md>), [Caesar III](<../[PC] caesar_iii/README.md>) |
| **Cartas** | Mão e loja | **O jogo todo por toque** | [Balatro](<../[PC] balatro/README.md>) |
| **Terror** | Mapa, vida, munição | Inventário | [Resident Evil 3](<../[PC] resident_evil_3_nemesis/README.md>), [P.T.](<../[PS4] pt_silent_hills/README.md>) |

Estratégia e cartas são os que mais ganham: a tela de toque substitui o mouse.

## Blocos que se repetem

Construindo cada um uma vez, montamos o painel de quase qualquer jogo.

| Bloco | Precisa saber | Dificuldade |
|---|---|---|
| Barra de vida ou energia | Valor atual e máximo | ⭐ |
| Contador (moedas, munição) | Um número | ⭐ |
| Lista de missões | Números das missões e textos | ⭐⭐ |
| Inventário em grade | Itens, quantidades, ícones | ⭐⭐ |
| Mapa com posição | Coordenadas, sala atual, imagem do mapa | ⭐⭐⭐ |
| Equipar por toque | A **função do jogo** que equipa | ⭐⭐⭐ |
| Esconder o HUD de cima | Onde o jogo desenha o HUD | ⭐⭐⭐ |

## Desenho da tela

```
┌──────────────── 1240 px ────────────────┐
│  Vida ███████░░   Moedas 250    Sala 12 │  status: 130 px
├─────────────────────────────────────────┤
│                                         │
│           CONTEÚDO DA ABA               │  principal: 790 px
│        (mapa, itens, missões)           │
│                                         │
├─────────────┬─────────────┬─────────────┤
│    MAPA     │    ITENS    │   MISSÕES   │  abas: 160 px
└─────────────┴─────────────┴─────────────┘
```

| Faça | Evite |
|---|---|
| Usar cores, fontes e ícones do próprio jogo, lidos da cópia do jogador | Arte genérica que destoa |
| Abas embaixo, ao alcance dos polegares | Menus com vários níveis |
| Mostrar tela neutra no título e em vídeos | Dados velhos do save anterior |
| Permitir desligar o painel | Obrigar o uso |
| Fundo escuro | Branco forte, que ofusca |

## Ordem de construção

| Versão | Entrega |
|---|---|
| **0.1** | Painel abre e mostra vida ou um contador |
| **0.2** | Status completo, só leitura |
| **0.3** | Mapa com posição |
| **0.5** | Inventário, só leitura |
| **0.8** | Ações por toque |
| **1.0** | Visual do jogo, HUD de cima escondido, testado do começo ao fim |
