#!/bin/bash
exec python3 -B "$(cd "$(dirname "$0")" && pwd)/recomp-guide/tools/game_source.py" prepare-build "$@"
