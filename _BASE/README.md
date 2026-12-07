# 🧩 Base técnica

O que aprendemos dos ports que já funcionam no AYN Thor, organizado para reaplicar em outros jogos.

[← Voltar ao acervo](../README.md)

## Guias

| # | Guia | Responde |
|---|---|---|
| 1 | [O hardware do Thor](01_hardware_thor.md) | Quais são as telas, o chip e os limites? |
| 2 | [Métodos de recompilação](02_metodos_de_recompilacao.md) | Dá para portar este jogo? Com qual ferramenta? |
| 3 | [Do jogo ao APK](03_port_android.md) | Qual o passo a passo até rodar no Android? |
| 4 | [Duas telas](04_duas_telas.md) | Como colocar conteúdo na tela de baixo sem quebrar o jogo? |
| 5 | [Mecânicas da tela de baixo](05_mecanicas.md) | O que mostrar, conforme o tipo de jogo? |
| 6 | [Testes e depuração](06_testes.md) | Como validar e achar erros? |
| 7 | [Licenças e créditos](07_licencas.md) | O que podemos publicar? |

## Modelos prontos

| Pasta | Para quê |
|---|---|
| [modelo_duas_telas](modelo_duas_telas/README.md) | Código reutilizável da segunda tela (Java e C++) |
| [modelo_jogo_novo](modelo_jogo_novo/README.md) | Ficha em branco e plano de port para copiar |
| [ferramentas](ferramentas/acervo.py) | O que roda por trás de `baixar.sh` e `salvar.sh` |
| [preparar_build.sh](preparar_build.sh) | Copia um jogo para uma pasta onde dá para compilar |

## Caminho de um port novo

```mermaid
flowchart TD
    A[Escolher o jogo] --> B{Já existe port nativo?}
    B -- Sim --> F[Pôr a segunda tela]
    B -- Não --> C{Existe engine livre ou decompilação?}
    C -- Sim --> D[Compilar para Android ARM64]
    C -- Não --> E{Existe recompilador para o console?}
    E -- Sim --> D
    E -- Não --> X[Fica em observação]
    D --> F
    F --> G[Testar no Thor]
    G --> H[Publicar com créditos]
```

## De onde vem este conteúdo

Do código e das anotações dos próprios projetos, lidos em 07/12/2026. Principais fontes:

| Projeto | O que ensina | Licença |
|---|---|---|
| [Harvest Moon 64](https://github.com/igawa6/HarvestMoon64Recomp/blob/HEAD/docs/PORT_NOTES.md) | Superfície nativa na tela de baixo e envio do estado do jogo | GPL-3.0 |
| [The Minish Cap](https://github.com/samyost1/tmc-android) | Foco do controle, troca de telas e recuperação do painel | GPL |
| [Banjo-Kazooie](https://github.com/AurelioB/BanjoRecomp-Android/tree/HEAD/docs) | Arquitetura do painel, pastas e drivers de vídeo | GPL-3.0 |
| [Final Fantasy VII](https://github.com/bhuiyah/ff7-recomp-android/blob/HEAD/docs/NOTES.md) | Diário completo de um port de PC, medido no Thor | GPL-3.0 |
| [Lightning Returns](https://github.com/Lazaer-YZY/ff13-lr-recomp) | Xbox 360 e custo real da segunda tela | GPL-3.0 |
| [Metroid Prime Hunters](https://github.com/aabrole/HuntersRecomp/blob/HEAD/docs/FEEDBACK-ROUND-1.md) | Problemas que jogadores reais encontraram | GPL-3.0 |
| [Showdown DS](https://github.com/castdrian/showdown-ds) | Medidas das telas e Thor virtual | GPL-3.0 |
