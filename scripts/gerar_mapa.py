#!/usr/bin/env python3
"""Gera MAPA.md: diagrama, árvore anotada, tabela de projetos (com origem e progresso) e guia 'onde coloco X'.
Rode de novo sempre que mover ou criar pastas: python3 scripts/gerar_mapa.py"""
import re
from pathlib import Path
raiz = Path(__file__).resolve().parent.parent
IGN = {"scripts", "_modelo", "__pycache__", "node_modules"}
META = {"README.md", "projeto.yml", ".gitkeep", "CLAUDE.md", "CITATION.cff", "CATALOGACAO.md", "referencias.bib", "indice_leitura.csv"}

def yml(d):
    r = {}
    f = d / "projeto.yml"
    if f.exists():
        for l in f.read_text(encoding="utf-8").splitlines():
            if ":" in l and not l.lstrip().startswith("#"):
                k, v = l.split(":", 1); r[k.strip()] = v.strip().strip('"')
    return r

def origem(d):
    f = d / "README.md"
    if not f.exists(): return ""
    t = f.read_text(encoding="utf-8")
    m = re.search(r"## Origem.*?\n(.*)", t, re.S)
    return "<br>".join(l.strip()[2:] for l in m.group(1).splitlines() if l.strip().startswith("- ")) if m else ""

def conteudo(d):
    return sum(1 for f in d.rglob("*") if f.is_file() and f.name not in META and ".git" not in f.parts)

def subdirs(d):
    return sorted(x for x in d.iterdir() if x.is_dir() and not x.name.startswith(".") and x.name not in IGN)

def nid(p): return "n_" + re.sub(r"\W", "_", str(p.relative_to(raiz)))

projs = [d for d in sorted(raiz.rglob("projeto.yml")) if not (set(d.relative_to(raiz).parts) & IGN)]
projs = [p.parent for p in projs]
nome = raiz.name
out = [f"# Mapa de informação: {nome}", "",
       "Gerado por `scripts/gerar_mapa.py` (não edite à mão; edite `projeto.yml`, os READMEs ou `scripts/mapa_guia.md`).", ""]
guia = (raiz / "scripts" / "mapa_guia.md")
out += [guia.read_text(encoding="utf-8").strip(), ""] if guia.exists() else []

# 1) diagrama
out += ["## 1. Diagrama", "", "```mermaid", "graph LR", f'  R["{nome}"]']
for a in subdirs(raiz):
    out.append(f'  R --> {nid(a)}["{a.name}/"]')
    for b in subdirs(a):
        filhos = [p for p in projs if b in p.parents]
        if filhos:
            out.append(f'  {nid(a)} --> {nid(b)}["{b.name}/ ({len(filhos)} projetos)"]')
        else:
            out.append(f'  {nid(a)} --> {nid(b)}["{b.name}/"]')
out += ["```", ""]

# 2) árvore anotada
out += ["## 2. Árvore anotada", "", "`vazia` = ainda sem documentos migrados.", "", "```text"]
def arvore(d, nivel):
    for x in subdirs(d):
        n = conteudo(x); y = yml(x)
        ann = f"  # {y.get('titulo','')} [{y.get('status','')}, {y.get('sensibilidade','')}]" if y else ""
        marca = "" if n else "  (vazia)"
        out.append("  " * nivel + x.name + "/" + ann + (marca if not y else f"  ({n} arq.)" if n else "  (vazia)"))
        if nivel < 4: arvore(x, nivel + 1)
arvore(raiz, 0)
out += ["```", ""]

# 3) tabela
out += ["## 3. Projetos", "",
        "| Pasta | Título | Tipo | Status | Sensibilidade | Arquivos | Origem (a migrar de) |", "|---|---|---|---|---|---|---|"]
for d in projs:
    y = yml(d)
    out.append(f"| `{d.relative_to(raiz)}` | {y.get('titulo','')} | {y.get('tipo','')} | {y.get('status','')} | {y.get('sensibilidade','')} | {conteudo(d)} | {origem(d)} |")
out.append("")
tot = sum(conteudo(d) for d in projs)
out += [f"**Progresso da migração:** {sum(1 for d in projs if conteudo(d))}/{len(projs)} projetos com conteúdo; {tot} arquivos de conteúdo.", ""]
(raiz / "MAPA.md").write_text("\n".join(out), encoding="utf-8")
print(f"MAPA.md: {len(projs)} projetos, {tot} arquivos")

# --- sumário com hiperlinks no README.md (entre marcadores)
def _link_arvore(d, nivel, acc):
    for x in subdirs(d):
        rel = x.relative_to(raiz).as_posix()
        y = yml(x)
        desc = f" — {y['titulo']} · `{y.get('status','')}`" if y else ""
        acc.append("  " * nivel + f"- [{x.name}/]({rel}/){desc}")
        if nivel < 3: _link_arvore(x, nivel + 1, acc)
_guias = [n for n in ["MAPA.md", "MAPA_GERAL.md", "INDICE.md", "CONVENCOES.md", "vocabulario.md", "CLAUDE.md"] if (raiz / n).exists()]
_sum = ["**Guias:** " + " · ".join(f"[{n}]({n})" for n in _guias), ""]
_link_arvore(raiz, 0, _sum)
_rd = raiz / "README.md"
if _rd.exists():
    _t = _rd.read_text(encoding="utf-8")
    _b = "<!-- MAPA:INICIO -->\n" + "\n".join(_sum) + "\n<!-- MAPA:FIM -->"
    if "<!-- MAPA:INICIO -->" in _t:
        _rd.write_text(re.sub(r"<!-- MAPA:INICIO -->.*?<!-- MAPA:FIM -->", lambda m: _b, _t, flags=re.S), encoding="utf-8")
