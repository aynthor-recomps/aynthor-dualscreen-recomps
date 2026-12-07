# 1. O hardware do Thor

[← Base técnica](README.md)

| | Tela de cima | Tela de baixo |
|---|---|---|
| Resolução | 1920 × 1080 (16:9) | **1240 × 1080** (quase quadrada, 1,15:1) |
| Tamanho da imagem | 132,8 × 74,7 mm | 75,1 × 65,4 mm |
| Número no Android | Display 0, o principal | Display 4, "Screen-2" (visto em dois projetos) |
| Tipo | Padrão | `FLAG_PRESENTATION`, com toque próprio |
| Atualização | 120 Hz | 120 Hz medidos pelo FF7; 60 Hz segundo o Showdown DS |

> **Nunca fixe o número 4 no código.** Peça ao Android a lista de telas de apresentação; o número pode mudar com outro aparelho ou firmware.

| Componente | Thor usado nos testes dos projetos |
|---|---|
| Chip | Snapdragon 8 Gen 2 (QCS8550) |
| Vídeo | Adreno 740, Vulkan |
| Sistema | Android 13 (API 33) |
| Arquitetura | `arm64-v8a` |

Há modelos com chip e memória diferentes. Anote sempre em qual o teste foi feito.

## O que isso muda no projeto

| Fato | Consequência |
|---|---|
| A tela de baixo é quase quadrada | Imagem 16:9 ou 4:3 esticada fica deformada. Desenhe para 1240 × 1080 ou use barras |
| Ela é pequena | Texto de pelo menos 32 px. Alvos de toque de 110 px (cerca de 6,7 mm) |
| Os polegares ficam nos controles | Toque serve para ações rápidas, não para ação contínua |
| A barra de navegação ocupa cerca de 70 px | Ative tela cheia na janela **de baixo** também |
| O layout do Thor é estilo Nintendo | A e B trocados em relação ao Xbox. Ofereça opção de troca |
| A bateria cai jogando em USB de 900 mA | Meça desempenho com a bateria carregada; FF7 caiu de 39 para 21 FPS com 5% |

## Orçamento de desempenho

Lightning Returns mediu o custo da segunda tela no Thor, a 60 fps: **1% low de 44,4 contra 44,5 fps e +0,4 W**. O segredo é desenhar em **thread própria, a 30–40 fps**, nunca nas threads do jogo. Essa é a nossa meta.
