#!/usr/bin/env bash
# Regra de ouro 4: registra uma mudança no changelog do mês e atualiza o README da pasta.
# Uso: bash scripts/registrar_mudanca.sh "Título curto" "Área" "O que mudou e por quê" [arquivos...]
# Variável opcional: DATA=AAAA-MM-DD (registro retroativo)
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
CL="$(ls -d *changelogs | head -1)"
TIT="${1:?título}"; AREA="${2:?área}"; DESC="${3:?o que mudou e por quê}"; shift 3 || true
DATA="${DATA:-$(date +%F)}"; HORA="$(date +%H:%M)"
ARQ="$*"
if [ -z "$ARQ" ]; then ARQ="$({ git diff --cached --name-only | grep -v "^$CL/" | head -12 | sed 's/.*/`&`/' | paste -sd, - | sed 's/,/, /g'; } || true)"; fi
F="$CL/${DATA:0:7}.md"
[ -f "$F" ] || printf '# Changelog %s\n\nUma entrada por mudança, em ordem cronológica.\n' "${DATA:0:7}" > "$F"
{ printf '\n## %s %s — %s\n' "$DATA" "$HORA" "$TIT"
  printf -- '- **Área:** %s\n- **Mudança:** %s\n' "$AREA" "$DESC"
  if [ -n "$ARQ" ]; then printf -- '- **Arquivos:** %s\n' "$ARQ"; fi; } >> "$F"
python3 scripts/gerar_changelog_readme.py
git add "$CL" 2>/dev/null || true
echo "registrado em $F"
