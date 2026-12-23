# ==========================================================================
# Jornada SQL - atalhos
#
#   make ajuda      lista tudo
#
# Nada aqui e obrigatorio: todo `make` corresponde a um comando `docker` que
# esta em docs/comandos.md. Tres atalhos acompanham o curso inteiro:
#   make status               onde eu parei?  (o banco e as aulas ja feitas)
#   make conferir e=6 n=junior   fiz certo?   (uma aula, item por item)
#   make feito e=6 n=junior      marca a aula como feita
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC := docker compose
CONTAINER ?= postgres_liga_sudoers_sql
export CONTAINER

# Cria o .env na primeira vez (so para voce poder trocar uma porta ocupada).
$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)

.PHONY: ajuda verificar subir status conferir feito desmarcar derruba limpar logs consertar diagnostico psql

ajuda:       ## mostra esta ajuda
	@echo ""
	@echo "  Jornada SQL"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-12s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  e = a aula, de 1 a 8 (e=0 confere so o ambiente)"
	@echo "  n = o nivel: junior, pleno, senior, especialista ou sudoers (sem n: junior)"
	@echo ""

verificar:   ## confere Docker, porta e memoria ANTES de subir
	@bash scripts/verificar.sh

subir:       ## sobe o banco e espera ele ficar pronto
	@. scripts/comum.sh && docker_ok && $(DC) up -d
	@bash scripts/esperar.sh subindo
	@echo ""
	@echo "  Banco no ar."
	@echo "  Primeira vez? Comece em aulas/junior/aula-01.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

status:      ## onde eu parei? o banco, as aulas ja feitas e a proxima
	@bash scripts/status.sh

conferir:    ## fiz certo? confere UMA aula, item por item (make conferir e=6 n=junior)
	@bash scripts/conferir.sh "$(e)" "$(n)"

feito:       ## marca uma aula como feita (make feito e=6 n=junior)
	@bash scripts/feito.sh marcar "$(e)" "$(n)"

desmarcar:   ## desfaz a marca de uma aula (make desmarcar e=6 n=junior)
	@bash scripts/feito.sh desmarcar "$(e)" "$(n)"

derruba:     ## para o container (MANTEM os dados e as marcas)
	@. scripts/comum.sh && docker_ok && $(DC) down

limpar:      ## para tudo e APAGA o banco (as marcas das aulas continuam)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## mostra as ultimas linhas do log do banco
	$(DC) logs --tail 80 postgres_liga_sudoers

consertar:   ## recria o container (NAO apaga os dados)
	@. scripts/comum.sh && docker_ok && $(DC) up -d --force-recreate
	@bash scripts/esperar.sh subindo

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

psql:        ## abre o psql no banco do curso (saia com \q)
	@bash scripts/esperar.sh && docker exec -it -e INPUTRC=/infra/inputrc $(CONTAINER) psql -P pager=off -U sudoers -d liga_sudoers
