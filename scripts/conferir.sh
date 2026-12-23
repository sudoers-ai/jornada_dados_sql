#!/usr/bin/env bash
# ==========================================================================
# make conferir e=N n=NIVEL - "fiz certo?"
#
# e=0        o ambiente e as tabelas do curso
# e=1 a 8    uma aula: as tabelas de que ela precisa e o que ela deixa no banco
# n          junior (padrao), pleno, senior, especialista ou sudoers
#
# Olha o ESTADO do banco, e nao o que voce digitou. So le: nao altera nada.
# Cada ❌ aponta o titulo do roteiro que resolve. As conferencias de cada aula
# estao em scripts/aulas.txt.
# ==========================================================================
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

e="${1:-}"
case "$e" in
  [0-8]) ;;
  *) echo "uso: make conferir e=N n=NIVEL   (e é a aula, de 1 a 8, ou 0 para o ambiente)"
     echo "     ex.: make conferir e=6 n=junior"; exit 1 ;;
esac
n=$(nivel_valido "${2:-}") || { uso_nivel "$2"; exit 1; }

docker_ok || exit 1
erros=0; avisos=0
ok()    { echo -e "  ${V}✅${F} $1"; }
erro()  { echo -e "  ${R}❌${F} $1"; erros=$((erros + 1)); }
aviso() { echo -e "  ${A}⚠️ ${F} $1"; avisos=$((avisos + 1)); }

echo
if [ "$e" = 0 ]; then echo -e "  ${N}Ambiente${F}"
else echo -e "  ${N}Aula $e, $(nome_nivel "$n")${F}  ${C}aulas/$n/aula-0$e.md${F}"; fi
echo

case "$(saude)" in
  healthy) ;;
  starting) bash scripts/esperar.sh || exit 1 ;;
  *) erro "o banco está fora do ar. Rode ${N}make subir${F} e confira de novo."; echo; exit 1 ;;
esac

conferir_tabela() {   # nome da tabela do curso
  local t="$1" x esperado=""
  for x in $TABELAS_CURSO; do [ "${x%%=*}" = "$t" ] && esperado="${x#*=}"; done
  case "$(tabela_curso "$t" "$esperado")" in
    ok)       ok "$t: ${esperado%%:*} linhas, como vieram" ;;
    ausente)  erro "a tabela $t não existe (docs/faq.md, \"Uma tabela do curso sumiu ou mudou\")" ;;
    alterada) erro "a tabela $t está diferente do original: os seus resultados não vão bater com os do roteiro (docs/faq.md, \"Uma tabela do curso sumiu ou mudou\")" ;;
  esac
}

if [ "$e" = 0 ]; then
  ok "banco no ar (PostgreSQL $(valor "SHOW server_version" | cut -d' ' -f1))"
  for x in $TABELAS_CURSO; do conferir_tabela "${x%%=*}"; done
else
  deixa=0
  while IFS='|' read -r nivel aula tipo texto sql secao; do
    [ "$nivel" = "$n" ] && [ "$aula" = "$e" ] || continue
    if [ "$tipo" = usa ]; then
      for t in $texto; do conferir_tabela "$t"; done
    else
      deixa=1
      if [ "$(valor "$sql")" = t ]; then ok "$texto"
      else erro "$texto (roteiro, \"$secao\")"; fi
    fi
  done < <(grep -vE '^(#|$)' scripts/aulas.txt)
  if [ "$deixa" = 0 ]; then
    aviso "esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro."
  fi
  if grep -qE '^#{1,2} .*[Ee]xerc' "aulas/$n/aula-0$e.md"; then
    aviso "respondeu aos exercícios do fim do roteiro antes de olhar a resposta?"
  fi
fi

echo
if [ "$erros" -gt 0 ]; then
  echo -e "  ${R}$erros item(ns) para resolver.${F} Siga o que está entre parênteses e confira de novo."
  [ "$e" -ge 6 ] && echo -e "  ${C}Já fez outra aula depois desta? As aulas 6 a 8 recriam as mesmas tabelas: veja docs/faq.md${F}"
  [ "$e" -ge 7 ] && echo -e "  ${C}Esqueceu o WHERE num UPDATE ou DELETE? Volte ao bloco que cria as tabelas, no começo do roteiro, e refaça a partir dele.${F}"
  echo; exit 1
fi
if [ "$e" = 0 ]; then echo -e "  ${V}Tudo certo.${F} Onde continuar: ${N}make status${F}"
elif feita "$n" "$e"; then echo -e "  ${V}Tudo certo.${F} Esta aula já está marcada como feita."
else echo -e "  ${V}Tudo certo.${F} Marque a aula: ${N}make feito e=$e n=$n${F}"; fi
echo
