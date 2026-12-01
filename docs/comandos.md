# ⌨️ Comandos

> ⬅️ [README principal](../README.md)

Todo `make` deste repositório é um atalho para um comando `docker` ou um script. Rode
sempre na **pasta raiz** do repositório, fora do `psql`.

| `make` | Comando equivalente |
|---|---|
| `make verificar` | `bash scripts/verificar.sh` |
| `make subir` | `docker compose up -d` |
| `make status` | `bash scripts/status.sh` |
| `make conferir e=6 n=junior` | `bash scripts/conferir.sh 6 junior` |
| `make feito e=6 n=junior` | `bash scripts/feito.sh marcar 6 junior` (anota no arquivo `.progresso`) |
| `make desmarcar e=6 n=junior` | `bash scripts/feito.sh desmarcar 6 junior` |
| `make psql` | `docker exec -it -e INPUTRC=/infra/inputrc postgres_liga_sudoers_sql psql -P pager=off -U sudoers -d liga_sudoers` |
| `make derruba` | `docker compose down` |
| `make limpar` | `bash scripts/limpar.sh`: mostra o que vai apagar, pede `APAGAR` e roda `docker compose down -v` (**apaga o banco**; as marcas das aulas continuam) |
| `make logs` | `docker compose logs --tail 80 postgres_liga_sudoers` |
| `make consertar` | `docker compose up -d --force-recreate` |
| `make diagnostico` | `bash scripts/diagnostico.sh` |

Sem `make`? Os comandos da direita funcionam do mesmo jeito. Antes da primeira vez,
crie o `.env`: `cp .env.example .env`.

> O `-P pager=off` desliga o paginador do `psql`: sem ele, um resultado longo abre uma
> tela (`--More--`) que engole o próximo bloco que você colar. O `INPUTRC` desliga o
> *bracketed paste* (veja [`infra/inputrc`](../infra/inputrc)).

## Dentro do `psql`

| Comando | Faz |
|---|---|
| `\d` | lista as tabelas |
| `\d pessoas` | mostra as colunas de uma tabela |
| `\q` | sai do `psql` |

Todo comando SQL termina com **ponto e vírgula**. Se o prompt mudou de `=#` para `-#`, o
`psql` está esperando o resto do comando: digite `;` e Enter.
