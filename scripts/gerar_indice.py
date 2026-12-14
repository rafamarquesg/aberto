#!/usr/bin/env python3
"""Gera INDICE.md a partir dos projeto.yml (formato simples 'chave: valor')."""
import sys
from pathlib import Path
raiz = Path(__file__).resolve().parent.parent
linhas = []
for y in sorted(raiz.rglob("projeto.yml")):
    rel = y.parent.relative_to(raiz)
    if rel.parts and rel.parts[0] == "_modelo":
        continue
    d = {}
    for l in y.read_text(encoding="utf-8").splitlines():
        if ":" in l and not l.lstrip().startswith("#"):
            k, v = l.split(":", 1); d[k.strip()] = v.strip().strip('"')
    linhas.append((str(rel), d))
out = ["# Índice (gerado por scripts/gerar_indice.py; não edite à mão)", "",
       f"{len(linhas)} projetos.", "",
       "| Pasta | Título | Tipo | Status | Sensibilidade | Prazo |", "|---|---|---|---|---|---|"]
for rel, d in linhas:
    out.append(f"| `{rel}` | {d.get('titulo','')} | {d.get('tipo','')} | {d.get('status','')} | {d.get('sensibilidade','')} | {d.get('prazo','')} |")
(raiz / "INDICE.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"INDICE.md: {len(linhas)} projetos")
