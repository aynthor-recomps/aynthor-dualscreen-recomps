# 4. Duas telas

[← Base técnica](README.md) · [Código pronto](modelo_duas_telas/README.md)

## Como funciona

A tela de baixo é uma segunda tela do Android. O jogo fica em uma *activity* na de cima; o painel é uma janela do tipo **`Presentation`** na de baixo. Tudo no mesmo app.

```mermaid
flowchart LR
    subgraph JOGO["Thread do jogo"]
        G[Jogo] -- "1x por quadro" --> S[Foto do estado]
        C[Fila de comandos] --> G
    end
    subgraph PAINEL["Tela de baixo"]
        P[Desenho a 30 fps]
        T[Toque]
    end
    S -- só leitura --> P
    T -- "usar item 3" --> C
```

Duas regras sustentam tudo:

1. **O painel nunca lê a memória do jogo direto.** O jogo publica uma cópia (a "foto") uma vez por quadro.
2. **O painel nunca altera o jogo direto.** Ele enfileira um comando, e o jogo executa no próximo quadro.

Sem isso, aparecem travamentos raros e impossíveis de reproduzir.

## As 12 regras

| # | Regra | O que acontece se ignorar |
|---|---|---|
| 1 | Janela de baixo com `FLAG_NOT_FOCUSABLE` | Um toque embaixo **rouba o controle** do jogo. O toque continua funcionando com a flag |
| 2 | `setCancelable(false)` | O botão **B vira "voltar" e fecha o painel** no meio do jogo |
| 3 | Tela cheia também na janela de baixo | Sobra uma faixa preta de cerca de 70 px |
| 4 | Buscar a tela por `DISPLAY_CATEGORY_PRESENTATION` | Número fixo quebra em outro aparelho |
| 5 | Nunca usar a tela onde o jogo está | O painel cobre o jogo |
| 6 | Fechar o painel em `onPause` e também em `onStop` | Vazamento de janela e fechamento do app |
| 7 | Reabrir se o sistema fechar sozinho | A tela de baixo fica morta até reiniciar o jogo |
| 8 | Ao fechar de propósito, **limpar a referência antes** | O aviso de fechamento chega atrasado e reabre o painel sem querer |
| 9 | Numerar cada superfície criada | O fim atrasado da antiga apaga a nova: tela preta permanente |
| 10 | Envolver a abertura em `try/catch` | Se outro app ocupar a tela, o jogo inteiro cai |
| 11 | Respeitar a proporção 1240 × 1080 | Imagem esticada: foi reclamação real no Metroid Hunters |
| 12 | `FLAG_KEEP_SCREEN_ON` | A tela de baixo apaga, pois não recebe botões |

As regras 1 a 10 e a 12 já estão no [modelo](modelo_duas_telas/README.md).

## Três jeitos de desenhar

| Jeito | Quando usar | Custo |
|---|---|---|
| **View com Canvas** | Vida, inventário, listas, mapa simples. **Comece por aqui** | Baixo |
| **SurfaceView nativa** (Vulkan/OpenGL) | Mapa 3D ou gráficos do próprio jogo | Médio |
| **Segunda imagem do jogo** | DS, 3DS e Wii U, que já têm duas telas | Já existe no jogo |

Na SurfaceView, a superfície deixa de valer **assim que `surfaceDestroyed()` termina**. Espere o desenho parar antes de sair da função, com limite de tempo (o Harvest Moon usa 250 ms).

## Como pegar os dados do jogo

| Tipo de port | Técnica | Dificuldade |
|---|---|---|
| Engine livre ou decompilação | Ler as variáveis pelo nome: `player.health` | Fácil |
| N64Recomp | Escrever um *patch* em C que roda dentro do jogo | Média |
| Outras recompilações | Achar o endereço na memória e ler | Difícil |

### Achando endereços

1. Procure primeiro: decompilações, *cheats*, RetroAchievements e randomizers já listam muitos endereços.
2. Se não houver, use um emulador com busca de memória: anote a vida, leve dano, filtre o que mudou, repita.
3. Confirme em três lugares diferentes do jogo.
4. Ligue cada endereço ao **hash da versão**. Em outra versão, desative o painel em vez de mostrar lixo.

### Cuidados

| Cuidado | Exemplo real |
|---|---|
| **O jogo tem dados falsos no título** | Harvest Moon cria um save fictício ao ligar; o painel precisa saber se há partida ativa |
| **Ordem dos bytes** | N64, GameCube, Wii, X360 e PS3 são *big-endian*; o Thor é *little-endian* |
| **Número do item não é número da imagem** | Harvest Moon mostrava um bebê no lugar de uma pedra |
| **Versão da foto** | Comece a estrutura com um número fixo de identificação e um de versão |

## Trocar as telas de lugar

Algumas pessoas querem o jogo embaixo. Uma `Presentation` **não abre na tela principal**; nesse caso o painel vira uma activity. A tela do jogo é definida na abertura, então a troca só vale ao reiniciar o app.

Os projetos divergem sobre o foco dessa activity: o Minish Cap a mantém focável, porque a tela principal sem foco gera "app não responde"; o FF VII a deixa sem foco e repassa os botões. **Teste no Thor antes de escolher.** Nosso modelo ainda não faz a troca.
