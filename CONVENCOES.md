# Convenções

Leia também `vocabulario.md`. Quem decidiu o quê e por quê: `PERSONAS_ARQUITETURA.md` (repositório `fsp`, branch `claude/dazzling-knuth-tywjx2`).

## 1. Estrutura
Três níveis: **área / projeto / etapa** (agrupadores como `pesquisa/artigos` fazem parte da área). O nome da pasta do projeto é seu identificador e **nunca é renomeado**; só o título (em `projeto.yml`) pode mudar.
Pastas migradas de outros repositórios mantêm a estrutura interna (preserva links e histórico). Projetos **novos** nascem de `_modelo/` com `scripts/novo_projeto.sh`.

## 2. Nomes de arquivo e pasta
ASCII, minúsculas, `_` no lugar de espaço, sem acento. Datas `aaaa-mm-dd`. Versão `_v02`. Nada de `final`, `novo`, `copia`, `(1)`.
Literatura: `autor_ano_tema.pdf` (ex.: `geronimus_2006_weathering.pdf`); chave de citação `geronimus2006weathering`.

## 3. Metadados
Todo projeto tem `README.md` (objetivo, estado, próximo passo) e `projeto.yml` (campos do `_modelo/`). O `INDICE.md` e o `MAPA.md` da raiz são gerados: `python3 scripts/gerar_indice.py && python3 scripts/gerar_mapa.py`. Não edite à mão.

## 4. Dados e sensibilidade
Dados brutos **nunca** entram no Git. Ficam no Drive restrito; o projeto guarda `dados/LEIAME.md` (onde está, quem acessa, hash) e `dicionario.csv` (variáveis, sem valores). Exceções ao bloqueio do hook: `.permitidos`. Instale o hook uma vez por clone: `bash scripts/instalar_hook.sh`.

## 5. Branches
`main` estável. Trabalho em branch `tema/descricao`. Ao encerrar: tag `arquivo/<nome>` e apagar a branch.

## 6. Claude
`CLAUDE.md` da raiz é curto. Leitura em camadas: `INDICE.md` → `README.md` do projeto → `CLAUDE.md` do projeto (só regras específicas). Em pastas pesadas, localizar com busca antes de abrir.
Este `CLAUDE.md` já contém a PARTE 0; se instalar o kit global, não duplique (o script do kit troca só o bloco marcado).
