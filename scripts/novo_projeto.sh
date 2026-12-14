#!/usr/bin/env bash
# Uso: bash scripts/novo_projeto.sh <area/slug> "<Título>" [tipo]
# Ex.:  bash scripts/novo_projeto.sh 01_pesquisa/01_artigos/meu_artigo "Meu artigo" artigo
set -e
cd "$(git rev-parse --show-toplevel)"
dest="$1"; titulo="${2:?informe o título}"; tipo="${3:-projeto}"
[[ "$dest" =~ ^[a-z0-9_/]+$ ]] || { echo "Use só minúsculas, números, _ e /"; exit 1; }
[ -e "$dest" ] && { echo "Já existe: $dest"; exit 1; }
cp -r _modelo "$dest"
sed -i "s|__TITULO__|$titulo|g; s|__TIPO__|$tipo|g; s|__DATA__|$(date +%F)|g" "$dest/README.md" "$dest/projeto.yml"
python3 scripts/gerar_indice.py
echo "Criado: $dest"
