#!/usr/bin/env bash
# ==========================================================================
# make status - "onde eu parei?"
#
# Mostra o banco, as aulas marcadas com `make feito` e a proxima. So le.
# O detalhe de uma aula:  make conferir e=N n=NIVEL
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
docker_ok || exit 1

echo
estado=$(saude); pronto=0
case "$estado" in
  healthy)  echo -e "  ${N}banco${F}    ${V}● pronto${F}"; pronto=1 ;;
  starting) echo -e "  ${N}banco${F}    ${A}● iniciando${F} (espere e rode de novo)" ;;
  ausente)  echo -e "  ${N}banco${F}    ${C}○ fora do ar${F} (make subir; os seus dados ficam guardados)" ;;
  *)        echo -e "  ${N}banco${F}    ${R}● parado${F} (make subir; o motivo, se não subir: make logs)" ;;
esac
if [ "$pronto" = 1 ]; then
  ruins=""
  for x in $TABELAS_CURSO; do
    t="${x%%=*}"; [ "$(tabela_curso "$t" "${x#*=}")" = ok ] || ruins="$ruins $t"
  done
  if [ -z "$ruins" ]; then echo -e "  ${N}tabelas${F}  ${V}✅${F} as 9 tabelas do curso estão como vieram"
  else echo -e "  ${N}tabelas${F}  ${A}⚠️ ${F} diferentes do original:$ruins (make conferir e=0)"; fi
fi

echo
echo -e "  ${N}aulas feitas${F}      1  2  3  4  5  6  7  8"
for n in $NIVEIS; do
  linha=""
  for e in 1 2 3 4 5 6 7 8; do feita "$n" "$e" && linha="$linha ✅" || linha="$linha ⬜"; done
  printf "    %s" "$(nome_nivel "$n")"
  # o printf conta bytes, e nao letras: completa os espacos a mao
  nome=$(nome_nivel "$n"); largura=${#nome}
  printf "%*s%s\n" $((13 - largura)) "" "$linha"
done
echo

# a proxima: segue no nivel da ultima aula marcada; nivel completo, o seguinte
ultimo=""
[ -f "$PROGRESSO" ] && ultimo=$(tail -1 "$PROGRESSO" | awk '{print $1}')
ordem="${ultimo:-junior}"; achou=0
for n in $NIVEIS; do
  [ "$n" = "${ultimo:-junior}" ] && achou=1
  [ "$achou" = 1 ] && [ "$n" != "${ultimo:-junior}" ] && ordem="$ordem $n"
done
for n in $ordem $NIVEIS; do
  for e in 1 2 3 4 5 6 7 8; do
    if ! feita "$n" "$e"; then
      echo -e "  ➡️  próxima: ${N}aula $e, $(nome_nivel "$n")${F}: aulas/$n/aula-0$e.md"
      [ "$pronto" = 1 ] || echo -e "      antes, suba o banco: ${N}make subir${F}"
      echo -e "      ${C}terminou a aula? make feito e=$e n=$n${F}"
      echo; exit 0
    fi
  done
done
echo -e "  🏁 ${N}Você marcou as 8 aulas nos cinco níveis. Parabéns!${F}"
echo
