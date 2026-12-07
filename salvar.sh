#!/bin/bash
exec python3 -B "$(cd "$(dirname "$0")" && pwd)/_BASE/ferramentas/acervo.py" salvar "$@"
