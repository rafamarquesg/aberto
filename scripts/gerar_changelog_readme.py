#!/usr/bin/env python3
"""Atualiza o README da pasta de changelogs (regra de ouro 3): resumo por mês."""
import re
from pathlib import Path
raiz = Path(__file__).resolve().parent.parent
cl = next(raiz.glob("*changelogs"))
L = ["# Changelogs", "",
     "Registro de **toda mudança** neste repositório, inclusive edições no GitHub (regra de ouro 4). Um arquivo `AAAA-MM.md` por mês, uma entrada por mudança.", "",
     "## Como registrar",
     "`bash scripts/registrar_mudanca.sh \"título\" \"área\" \"o que mudou e por quê\"` (opcional: lista de arquivos; `DATA=AAAA-MM-DD` para registro retroativo). O hook de pré-commit bloqueia commit sem entrada aqui.", "",
     "## Resumo por mês", "", "| Mês | Entradas | Última mudança |", "|---|---|---|"]
for f in sorted(cl.glob("????-??.md"), reverse=True):
    t = f.read_text(encoding="utf-8")
    ent = re.findall(r"^## (.+)$", t, re.M)
    L.append(f"| [{f.stem}]({f.name}) | {len(ent)} | {ent[-1] if ent else ''} |")
(cl / "README.md").write_text("\\n".join(L) + "\\n", encoding="utf-8")
