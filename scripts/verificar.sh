#!/usr/bin/env bash
# ==========================================================================
# Confere o terreno ANTES de subir o banco: Docker, Compose v2, porta, memoria
# e a versao do banco que ja existia. So le.
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
[ -f .env ] && set -a && . ./.env && set +a
PORTA_BANCO="${PORTA_BANCO:-5434}"
VERSAO="${VERSAO_POSTGRES:-16}"
erros=0
ok()    { echo -e "  ${V}✅${F} $1"; }
aviso() { echo -e "  ${A}⚠️ ${F} $1"; }
erro()  { echo -e "  ${R}❌${F} $1"; erros=$((erros + 1)); }

echo
echo -e "${N}Conferindo o ambiente${F}"
echo
if ! command -v docker >/dev/null 2>&1; then
  erro "Docker não encontrado. Instale: https://docs.docker.com/get-docker/"
  echo; exit 1
fi
if ! docker info >/dev/null 2>&1; then
  erro "O Docker está instalado, mas não responde. Ele está aberto? (no Linux: sudo systemctl start docker)"
  echo; exit 1
fi
ok "Docker respondendo ($(docker --version | awk '{print $3}' | tr -d ','))"
if docker compose version >/dev/null 2>&1; then
  ok "Docker Compose v2 ($(docker compose version --short 2>/dev/null))"
else
  erro "Falta o Docker Compose v2. O comando é 'docker compose' (com espaço), não 'docker-compose'."
  echo "       Linux: sudo apt install docker-compose-v2 (Docker do Ubuntu) ou docker-compose-plugin (Docker instalado pelo site da Docker)"
fi

porta_ocupada() {
  if command -v ss >/dev/null 2>&1; then ss -ltn 2>/dev/null | awk '{print $4}' | grep -qE "[:.]$1\$"
  elif command -v lsof >/dev/null 2>&1; then lsof -iTCP:"$1" -sTCP:LISTEN >/dev/null 2>&1
  else (exec 3<>"/dev/tcp/127.0.0.1/$1") >/dev/null 2>&1; fi
}
if docker ps --format '{{.Names}}' | grep -qx "$CONTAINER"; then
  ok "porta $PORTA_BANCO em uso pelo próprio banco do curso — já está no ar"
elif porta_ocupada "$PORTA_BANCO"; then
  erro "a porta $PORTA_BANCO está ocupada por outro programa."
  echo "       O liga_sudoers usa a mesma porta: se ele estiver no ar, pare-o (make derruba, na pasta dele)."
  echo "       Ou abra o arquivo .env e troque PORTA_BANCO=$PORTA_BANCO por outra, ex.: PORTA_BANCO=$((PORTA_BANCO + 100))"
else
  ok "porta $PORTA_BANCO livre"
fi

mem_gb=$(( $(docker info --format '{{.MemTotal}}' 2>/dev/null || echo 0) / 1024 / 1024 / 1024 ))
if [ "$mem_gb" -ge 2 ]; then ok "memória disponível para o Docker: ${mem_gb} GB"
else aviso "memória para o Docker abaixo de 2 GB. Aumente em Docker Desktop > Settings > Resources."; fi

# quem ja usava o repositorio: o banco antigo foi gravado por qual versao?
projeto=$(docker compose config 2>/dev/null | sed -n 's/^name: *//p' | head -1)
vol=$(docker volume ls -q --filter "label=com.docker.compose.volume=pgdata_liga_sudoers" --filter "label=com.docker.compose.project=$projeto" 2>/dev/null | head -1)
if [ -n "$vol" ] && docker image inspect "postgres:$VERSAO" >/dev/null 2>&1; then
  gravado=$(docker run --rm --network none -v "$vol":/v:ro --entrypoint sh "postgres:$VERSAO" -c 'cat /v/PG_VERSION 2>/dev/null' 2>/dev/null)
  if [ -n "$gravado" ] && [ "$gravado" != "$VERSAO" ]; then
    erro "o seu banco foi criado pelo PostgreSQL $gravado e este repositório usa o $VERSAO. Os dados estão guardados:"
    echo "       escreva VERSAO_POSTGRES=$gravado no arquivo .env (README, \"Já usava este repositório?\")"
  elif [ -n "$gravado" ]; then
    ok "o banco que você já tinha é da versão certa (PostgreSQL $gravado)"
  fi
fi

echo
if [ "$erros" -gt 0 ]; then
  echo -e "${R}${erros} problema(s) acima.${F} Corrija e rode ${N}make verificar${F} de novo."
  echo "Dúvidas: docs/faq.md"
  echo; exit 1
fi
echo -e "${V}Tudo certo.${F} Próximo passo: ${N}make subir${F}"
echo
