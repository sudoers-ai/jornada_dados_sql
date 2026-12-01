#!/usr/bin/env bash
# Junta, num relatorio so, tudo que o instrutor precisa para te ajudar.
# Copie a saida inteira e mande para ele.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
linha() { echo; echo "==================== $1 ===================="; }
semcor() { sed 's/\x1b\[[0-9;]*m//g'; }
linha "sistema"
uname -a
docker --version 2>&1
docker compose version 2>&1
echo "memoria do Docker: $(( $(docker info --format '{{.MemTotal}}' 2>/dev/null || echo 0) / 1024 / 1024 )) MB"
linha "arquivo .env"
[ -f .env ] && sed 's/^\(POSTGRES_PASSWORD=\).*/\1(oculta)/' .env || echo "(sem .env - usando os padroes)"
linha "container"
docker compose ps -a
linha "onde o aluno esta (make status)"
bash scripts/status.sh 2>&1 | semcor
linha "make conferir e=0"
bash scripts/conferir.sh 0 2>&1 | semcor
linha "ultimas linhas do log"
docker logs --tail 20 "$CONTAINER" 2>&1
