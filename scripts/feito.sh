#!/usr/bin/env bash
# ==========================================================================
# make feito e=N n=NIVEL  /  make desmarcar e=N n=NIVEL
#
# Anota no arquivo .progresso (fora do git) as aulas que voce ja fez. Quem
# marca e voce: as aulas 1 a 5 sao consultas e nao deixam rastro no banco.
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
acao="$1"; e="${2:-}"
case "$e" in
  [1-8]) ;;
  *) [ "$acao" = marcar ] && acao=feito
     echo "uso: make $acao e=N n=NIVEL   (e é a aula, de 1 a 8; ex.: make $acao e=1 n=junior)"; exit 1 ;;
esac
n=$(nivel_valido "${3:-}") || { uso_nivel "$3"; exit 1; }

if [ "$acao" = marcar ]; then
  if feita "$n" "$e"; then echo -e "  A aula $e do $(nome_nivel "$n") já estava marcada."
  else echo "$n $e" >> "$PROGRESSO"; echo -e "  ${V}✅${F} aula $e do $(nome_nivel "$n") marcada como feita."; fi
else
  if feita "$n" "$e"; then
    grep -vx "$n $e" "$PROGRESSO" > "$PROGRESSO.novo"; mv "$PROGRESSO.novo" "$PROGRESSO"
    echo -e "  ⬜ aula $e do $(nome_nivel "$n") desmarcada."
  else echo -e "  A aula $e do $(nome_nivel "$n") não estava marcada."; fi
fi
echo -e "  Para ver todas: ${N}make status${F}"
