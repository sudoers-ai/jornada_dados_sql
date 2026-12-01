#!/usr/bin/env bash
# Espera o banco ficar pronto, para ninguem rodar comando com ele ainda subindo.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
LIMITE=120
inicio=$(date +%s); avisou=0
while true; do
  e=$(saude)
  case "$e" in
    healthy)
      [ "$avisou" = 1 ] && echo -e "\r  ${V}✅${F} banco pronto                              "
      exit 0 ;;
    ausente)
      echo -e "  ${R}❌${F} o container $CONTAINER não existe. Rode: make subir"; exit 1 ;;
    exited|dead)
      echo -e "\n  ${R}❌${F} o banco parou logo depois de subir. O motivo: make logs"
      echo "     E consulte docs/faq.md"; exit 1 ;;
  esac
  agora=$(date +%s)
  if [ $((agora - inicio)) -ge "$LIMITE" ]; then
    echo -e "\n  ${R}❌${F} o banco não ficou pronto em ${LIMITE}s (estado: $e). O motivo: make logs"
    echo "     E consulte docs/faq.md"; exit 1
  fi
  avisou=1
  echo -ne "\r  ${A}⏳${F} esperando o banco ... ${C}$((agora - inicio))s${F}   "
  sleep 2
done
