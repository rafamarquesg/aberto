# Convenções

> **REGRA DE OURO 1: existe uma única branch, a `main`.** Não criar branches, não abrir pull request, não fazer fork. Commits pequenos e frequentes direto na `main`. Para marcar um ponto no tempo use tag (`arquivo/2026-12-entrega-x`), não branch.
>
> **REGRA DE OURO 2: todo texto acadêmico segue `/escrita`** (posição teórica, tom, fontes lidas na íntegra, ciclos de revisão). Texto completo: `.claude/commands/escrita.md`.
> **REGRA DE OURO 3: toda pasta tem `README.md` com o resumo do que há nela** (o que contém, estado, datas e prazos, próximo passo). Ao criar, migrar ou alterar uma pasta, atualize o README dela na mesma hora.
> **REGRA DE OURO 4: toda mudança é registrada em `changelogs/` (em `ringue`: `05_changelogs/`)**, num `.md` por mês, uma entrada por mudança (data, título, área, o que mudou e por quê, arquivos). Inclui edições no GitHub (branches, configurações, renomeações). Use `bash scripts/registrar_mudanca.sh "título" "área" "o que mudou e por quê"`; o hook bloqueia commit sem entrada.
> **REGRA DE OURO 5: existe um único repositório de artigos, teses, livros e referências: o banco (`03_banco`, em `ringue`).** Nenhum acervo paralelo em outros repositórios; PDF e referência nova entram no banco, catalogados conforme `03_banco/CATALOGACAO.md`. Diretrizes vindas de outro chat são registradas no banco (README/CATALOGACAO), não em arquivos soltos.

Leia também `vocabulario.md`. Quem decidiu o quê e por quê: `PERSONAS_ARQUITETURA.md` (repositório `fsp`, branch `claude/dazzling-knuth-tywjx2`).

## 1. Estrutura
Três níveis: **área / projeto / etapa** (agrupadores como `01_pesquisa/01_artigos` fazem parte da área). O nome da pasta do projeto é seu identificador e **nunca é renomeado**; só o título (em `projeto.yml`) pode mudar.
Pastas migradas de outros repositórios mantêm a estrutura interna (preserva links e histórico). Projetos **novos** nascem de `_modelo/` com `scripts/novo_projeto.sh`.

## 2. Nomes de arquivo e pasta
ASCII, minúsculas, `_` no lugar de espaço, sem acento. Datas `aaaa-mm-dd`. Versão `_v02`. Nada de `final`, `novo`, `copia`, `(1)`.
Literatura: `autor_ano_tema.pdf` (ex.: `geronimus_2006_weathering.pdf`); chave de citação `geronimus2006weathering`.

## 3. Metadados
Todo projeto tem `README.md` (objetivo, estado, próximo passo) e `projeto.yml` (campos do `_modelo/`). O `INDICE.md` e o `MAPA.md` da raiz são gerados: `python3 scripts/gerar_indice.py && python3 scripts/gerar_mapa.py`. Não edite à mão.

## 4. Dados e sensibilidade
Dados brutos **nunca** entram no Git. Ficam no Drive restrito; o projeto guarda `dados/LEIAME.md` (onde está, quem acessa, hash) e `dicionario.csv` (variáveis, sem valores). Exceções ao bloqueio do hook: `.permitidos`. Instale o hook uma vez por clone: `bash scripts/instalar_hook.sh`.

## 5. Regra de ouro (branches)
Só a `main`. Antes de commitar: `git pull`. Mensagem de commit começa com a área (`pesquisa:`, `proadi:`, `biblioteca:`). Se uma sessão do Claude criar branch por padrão, peça a ele para commitar na `main` e apague a branch criada.
Histórico e desfazer: `git log`, `git revert`; pontos de entrega: tags.

## 6. Claude
`CLAUDE.md` da raiz é curto. Leitura em camadas: `INDICE.md` → `README.md` do projeto → `CLAUDE.md` do projeto (só regras específicas). Em pastas pesadas, localizar com busca antes de abrir.
Este `CLAUDE.md` já contém a PARTE 0; se instalar o kit global, não duplique (o script do kit troca só o bloco marcado).
