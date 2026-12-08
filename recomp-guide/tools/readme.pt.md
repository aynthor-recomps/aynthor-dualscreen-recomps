<div align="center">

# 🎮 Jogos de Duas Telas para o AYN Thor

**Jogos nativos de Android que usam as duas telas. Sem emulador.**

[![Prontos](https://img.shields.io/badge/prontos-{{N_READY}}-2EA043?style=for-the-badge)](#-prontos-para-jogar) [![Em andamento](https://img.shields.io/badge/em_andamento-{{N_WIP}}-D29922?style=for-the-badge)](#-em-andamento) [![Em observação](https://img.shields.io/badge/em_observação-{{N_WATCH}}-6E7781?style=for-the-badge)](games-in-progress/WATCHLIST.md)

[English](README.md) · **Português**

</div>

As outras páginas estão em inglês.

## 🎯 Objetivo

Ter recompilações nativas funcionando **primeiro no macOS** (para testar no computador) e **depois no Android, nas duas telas do AYN Thor**. Este acervo reúne os ports que já existem; os nossos ficam em [aynthor-recomps](https://github.com/aynthor-recomps).

## 🧭 Por onde ir

| Eu quero… | Vá para |
|:--|:--|
| 🟢 **Jogar algo pronto** | [games-recompiled](games-recompiled/README.md) |
| 🚧 **Ver os jogos que ainda não estão 100%** | [games-in-progress](games-in-progress/README.md) |
| 🛠️ **Criar um jogo novo para o Thor** | [recomp-guide](recomp-guide/README.md) |
| ⚪ **Ver jogos ainda sem versão nativa** | [Em observação](games-in-progress/WATCHLIST.md) |

## 🕹️ Jogos por console

Clique em um número para ver os jogos.

{{GRID}}

> [!NOTE]
> A situação vem do que cada autor publicou, conferido em {{DATE}}. Ainda não testamos os jogos em um Thor.

## 🟢 Prontos para jogar

Terminados e estáveis, segundo os autores.

{{READY}}

## 🚧 Em andamento

Jogos nativos que ainda não estão 100%. 🟡 **Quase pronto:** feito para o Thor, mas em alpha, beta ou versão inicial. 🔵 **Falta adaptar:** roda em duas telas, mas não foi feito para o Thor ou vem em duas peças. 🟣 **Feito por nós:** nosso próprio port, ainda não testado em um Thor de verdade.

{{WIP}}

## ❓ Como jogar

1. Escolha um jogo acima e abra o link em **Baixar**, na página do autor.
2. Instale o arquivo `.apk` no Thor.
3. Abra e siga as instruções do autor para usar a **sua própria cópia** do jogo. Nenhum arquivo de jogo está incluído aqui.

## 📂 Como o repositório é organizado

```text
games-recompiled/      🟢 jogos prontos, por console
games-in-progress/     🚧 jogos que ainda não estão 100%, por console
recomp-guide/          🛠️ como criar novos jogos de duas telas
ports/                 🟣 nossos ports, cada um em seu repositório (não ficam aqui)
download.sh            baixa o código de um jogo
prepare-build.sh       copia para uma pasta onde dá para compilar
save.sh                guarda as nossas mudanças em um jogo
```

Quer mexer em um jogo? Veja [como modificar um jogo](recomp-guide/09-change-a-game.md) (em inglês).

## 🙏 Créditos

Todo o mérito é dos autores originais, creditados na página de cada jogo. Os jogos pertencem aos seus donos.

Listas usadas como fonte: [Dual-Screen-Games](https://github.com/codm2000/Dual-Screen-Games) e [GAFT](https://andreyvelsk.github.io/GAFT/).
