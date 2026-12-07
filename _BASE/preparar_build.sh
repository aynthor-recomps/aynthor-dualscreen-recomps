#!/bin/bash
# Copia o código de um jogo para uma pasta sem espaços nem colchetes, onde CMake e Gradle funcionam.
# Uso: ./_BASE/preparar_build.sh "[PC] balatro" [fonte|fonte_zip|fonte_extra/nome]
set -euo pipefail
raiz="$(cd "$(dirname "$0")/.." && pwd)"
jogo="${1:?Informe a pasta do jogo, ex.: \"[PC] balatro\"}"; jogo="${jogo%/}"
sub="${2:-fonte}"
origem="$raiz/$jogo/$sub"
[ -d "$origem" ] || { echo "Não existe: $origem" >&2; ls "$raiz/$jogo" >&2 || true; exit 1; }
nome="$(printf '%s-%s' "$jogo" "$sub" | tr 'A-Z' 'a-z' | sed -E 's/[^a-z0-9]+/-/g; s/^-+//; s/-+$//')"
destino="${THOR_BUILD:-$HOME/thor-build}/$nome"
mkdir -p "$destino"
# Sem --delete: preserva o que já foi compilado no destino.
rsync -a "$origem/" "$destino/"
echo "$destino"
