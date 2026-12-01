#!/usr/bin/env bash
# Cores e funcoes usadas pelo status.sh, conferir.sh e feito.sh.
# O que esta aqui so LE o ambiente: nada e criado, parado ou alterado.
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; N="\033[1m"; F="\033[0m"

CONTAINER="${CONTAINER:-postgres_liga_sudoers_sql}"
NIVEIS="junior pleno senior especialista sudoers"
PROGRESSO="${PROGRESSO:-.progresso}"

# healthy (pronto), starting (iniciando), exited (parado), ausente (nao criado)...
saude() {
  local e
  e=$(docker inspect -f '{{if eq .State.Status "running"}}{{if .State.Health}}{{.State.Health.Status}}{{else}}healthy{{end}}{{else}}{{.State.Status}}{{end}}' "$CONTAINER" 2>/dev/null | tr -d '[:space:]')
  echo "${e:-ausente}"
}

# roda um SELECT que devolve um valor so; vazio se der erro
valor() { docker exec "$CONTAINER" psql -XAtq -U sudoers -d liga_sudoers -c "$1" 2>/dev/null; }

docker_ok() {
  docker info >/dev/null 2>&1 && return 0
  echo; echo -e "  ${R}❌${F} O Docker não está respondendo. Ele está aberto? (make verificar)"; echo
  return 1
}

nome_nivel() {
  case "$1" in
    junior) echo "Júnior" ;; pleno) echo "Pleno" ;; senior) echo "Sênior" ;;
    especialista) echo "Especialista" ;; sudoers) echo "Sudoers" ;;
  esac
}

# os niveis aceitos, com ou sem acento e maiuscula
nivel_valido() {
  case "$(echo "$1" | tr '[:upper:]' '[:lower:]' | sed 's/ú/u/; s/ê/e/; s/Ú/u/; s/Ê/e/')" in
    ""|junior) echo junior ;; pleno) echo pleno ;; senior) echo senior ;;
    especialista) echo especialista ;; sudoers) echo sudoers ;;
    *) return 1 ;;
  esac
}

uso_nivel() {
  echo "nível desconhecido: $1"
  echo "     use n=junior, n=pleno, n=senior, n=especialista ou n=sudoers"
}

feita() { [ -f "$PROGRESSO" ] && grep -qx "$1 $2" "$PROGRESSO"; }

# tabelas do curso: nome, quantas linhas e o md5 do conteudo (do ddl/liga_sudoers.sql)
TABELAS_CURSO="pessoas=11:cbe394437ec118414606ec95c2608de7
salarios=9:6668abf7bb9f1ce7a1437d916a3e3637
notas=22:b771dcb819f88181c4e08652640f8e5c
datas=3:0d5f698c2bf9b54f5730c3c54ca221ef
pares=5:49ebbc051d60022e9c3ff5f36a92aa52
impares=6:0ce4b740822ddd43d991010314687777
pessoas2=0:d41d8cd98f00b204e9800998ecf8427e
a=2:2ac6a3b186286055a3a5bfe551ed517d
b=0:d41d8cd98f00b204e9800998ecf8427e"

# confere uma tabela do curso: ok, alterada ou ausente
tabela_curso() {
  local t="$1" esperado="$2" real
  real=$(valor "SELECT count(*) || ':' || md5(coalesce(string_agg(x::text, chr(10) ORDER BY x::text COLLATE \"C\"), '')) FROM public.$t x")
  if [ -z "$real" ]; then echo ausente
  elif [ "$real" = "$esperado" ]; then echo ok
  else echo alterada; fi
}
