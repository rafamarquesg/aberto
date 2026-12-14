# aberto

> **REGRA DE OURO 1: existe uma única branch, a `main`.** Não criar branches, não abrir pull request, não fazer fork. Commits pequenos e frequentes direto na `main`. Para marcar um ponto no tempo use tag (`arquivo/2026-12-entrega-x`), não branch.
>
> **REGRA DE OURO 2: todo texto acadêmico segue `/escrita`** (posição teórica, tom, fontes lidas na íntegra, ciclos de revisão). Texto completo: `.claude/commands/escrita.md`.
> **REGRA DE OURO 3: toda pasta tem `README.md` com o resumo do que há nela** (o que contém, estado, datas e prazos, próximo passo). Ao criar, migrar ou alterar uma pasta, atualize o README dela na mesma hora.
> **REGRA DE OURO 4: toda mudança é registrada em `changelogs/` (em `ringue`: `05_changelogs/`)**, num `.md` por mês, uma entrada por mudança (data, título, área, o que mudou e por quê, arquivos). Inclui edições no GitHub (branches, configurações, renomeações). Use `bash scripts/registrar_mudanca.sh "título" "área" "o que mudou e por quê"`; o hook bloqueia commit sem entrada.
> **REGRA DE OURO 5: existe um único repositório de artigos, teses, livros e referências: o banco (`03_banco`, em `ringue`).** Nenhum acervo paralelo em outros repositórios; PDF e referência nova entram no banco, catalogados conforme `03_banco/CATALOGACAO.md`. Diretrizes vindas de outro chat são registradas no banco (README/CATALOGACAO), não em arquivos soltos.

Repositório **público**. Reúne projetos abertos de Rafael Marques Geraldo, uma pasta por projeto, cada uma com `README.md` e `CITATION.cff`.

Regras: sem dados pessoais ou de pacientes, sem PDFs de editoras, sem e-mails pessoais. O hook de pré-commit bloqueia esses casos (`bash scripts/instalar_hook.sh`).
**Licença:** definida projeto a projeto pelo autor (ver `LICENCA_ESCOLHER.md`); enquanto não houver arquivo `LICENSE` na pasta, nenhum uso é concedido.

Ainda sem projetos. O NotificAI continua em [rafamarquesg/NotificAI](https://github.com/rafamarquesg/NotificAI), onde já estava.

## Sumário
<!-- MAPA:INICIO -->
**Guias:** [MAPA.md](MAPA.md) · [INDICE.md](INDICE.md) · [CONVENCOES.md](CONVENCOES.md) · [vocabulario.md](vocabulario.md) · [CLAUDE.md](CLAUDE.md)

- [changelogs/](changelogs/)
<!-- MAPA:FIM -->
