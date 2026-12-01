# -*- coding: utf-8 -*-
"""
Roda os blocos ```sql das aulas no banco do curso, como o aluno faria.

Ferramenta de quem MANTEM o repositorio (o aluno nao precisa dela). Ela cria
um container descartavel (postgres:16, sem porta publicada e sem volume), carrega
o ddl/liga_sudoers.sql e cola, numa sessao unica do psql por aula:

    1. os blocos ```sql da aula, na ordem em que aparecem;
    2. a alternativa CERTA de cada exercicio (bloco ou `codigo na linha`).

As alternativas erradas nao sao executadas: elas podem falhar de proposito.

Se um bloco falha, o script quebra. Se um comando nao acha nenhuma linha (0 rows,
UPDATE 0, DELETE 0, INSERT 0 0), ele avisa: o aluno que ve isso acha que errou.

Marcas (comentario na linha logo acima do bloco):
    <!-- falha-esperada -->   o bloco DEVE dar erro (a aula mostra o erro)
    <!-- sem-linhas -->       o SELECT deve voltar vazio, e a aula explica

O que nao e para executar (molde de sintaxe, outro banco) usa ```text.

Uso (na SUA maquina; precisa de docker e python3):
    python3 tests/rodar_aulas.py                     # tudo
    python3 tests/rodar_aulas.py --nivel junior      # um nivel
    python3 tests/rodar_aulas.py --nivel junior --aula 4 --mostrar
    python3 tests/rodar_aulas.py --acumulado         # um banco so para todas as
                                                     # aulas, sem recomecar: o
                                                     # caminho de quem faz o curso
                                                     # inteiro no mesmo banco
    python3 tests/rodar_aulas.py --duas-vezes        # cada aula repetida no mesmo
                                                     # banco (o aluno que refaz)
"""
import argparse
import os
import pathlib
import re
import subprocess
import sys
import time

RAIZ = pathlib.Path(__file__).resolve().parent.parent
NIVEIS = ["junior", "pleno", "senior", "especialista", "sudoers"]
NOME = f"rodar_aulas_sql_{os.getpid()}"
IMAGEM = "postgres:16"


def docker(*args, entrada=None):
    return subprocess.run(["docker", *args], capture_output=True, text=True, input=entrada)


def psql(banco, sql):
    return docker("exec", "-i", NOME, "timeout", "120", "psql", "-X", "-P", "pager=off",
                  "-v", "VERBOSITY=terse", "-U", "sudoers", "-d", banco, entrada=sql)


def ler(caminho):
    """Devolve (blocos, respostas). Cada item: dict(linha, sql, marca, oque)."""
    linhas = caminho.read_text(encoding="utf-8").split("\n")
    blocos, respostas = [], []
    exercicios, opcao, opcoes, questao, anterior = False, None, {}, "", ""
    i = 0
    while i < len(linhas):
        l = linhas[i]
        if re.match(r"^#{1,2} ", l):
            exercicios = bool(re.search(r"exerc", l, re.I))
            opcao, opcoes = None, {}
        elif re.match(r"^### ", l):
            questao, opcao, opcoes = l.strip("# ").strip(), None, {}
        m = re.match(r"^\s*(?:[-*]\s+)?\**([A-E])\)\**\s*(.*)$", l)
        if m and exercicios:
            opcao = m.group(1)
            codigo = re.match(r"^`([^`]+)`", m.group(2))
            if codigo:
                opcoes[opcao] = (i + 1, codigo.group(1))
        r = re.search(r"Respostas?\b(.*)$", l)
        if r and exercicios:
            for letra in re.findall(r"\b([A-E])\b", r.group(1).split("(")[0]):
                if letra in opcoes:
                    n, sql = opcoes[letra]
                    respostas.append(dict(linha=n, sql=sql, marca="", oque=f"resposta {letra}: {questao}"))
            opcao, opcoes = None, {}
        cerca = re.match(r"^(\s*)```(\w*)\s*$", l)
        if cerca and cerca.group(2):
            inicio, corpo, i = i + 1, [], i + 1
            while i < len(linhas) and not re.match(r"^\s*```+\s*$", linhas[i]):
                corpo.append(linhas[i])
                i += 1
            if cerca.group(2).lower() == "sql":
                marca = re.search(r"<!--\s*(falha-esperada|sem-linhas)\s*-->", anterior)
                if exercicios and opcao:
                    opcoes[opcao] = (inicio, "\n".join(corpo))
                else:
                    blocos.append(dict(linha=inicio, sql="\n".join(corpo),
                                       marca=marca.group(1) if marca else "", oque="exemplo"))
            anterior = ""
        elif l.strip():
            anterior = l
        i += 1
    return blocos, respostas


def sem_ponto_e_virgula(sql):
    """Verdadeiro se o bloco nao termina com ; (o psql ficaria esperando o resto)."""
    linhas = [re.sub(r"\s*--.*$", "", l).strip() for l in sql.split("\n")]
    linhas = [l for l in linhas if l]
    return bool(linhas) and not linhas[-1].endswith((";", "\\.")) and not linhas[-1].startswith("\\")


def barra_no_meio(sql):
    """Verdadeiro se um comando \\ do psql nao termina o bloco: colado num terminal com
    bracketed paste, ele engole as linhas seguintes, e o teste por stdin nao percebe."""
    linhas = [re.sub(r"\s+--.*$", "", l).strip() for l in sql.split("\n")]
    linhas = [l for l in linhas if l and not l.startswith("--")]
    return any(re.search(r"(^|\s)\\[a-z]", l) for l in linhas[:-1])


def executar(banco, itens):
    """Cola os itens numa sessao unica; devolve lista de (erros, saida)."""
    roteiro = []
    for n, it in enumerate(itens):
        roteiro += [f"\\echo @@{n}@@", f"\\warn @@{n}@@", it["sql"], ""]
    roteiro += ["\\echo @@fim@@", "\\warn @@fim@@"]
    p = psql(banco, "\n".join(roteiro))
    partes = []
    for texto in (p.stdout, p.stderr):
        d = {}
        pedacos = re.split(r"^@@(\d+|fim)@@$", texto, flags=re.M)
        for k in range(1, len(pedacos) - 1, 2):
            d[pedacos[k]] = pedacos[k + 1].strip("\n")
        partes.append(d)
    saida, erro = partes
    res = []
    for n in range(len(itens)):
        if str(n) not in erro:
            res.append((["o bloco anterior deixou o psql no meio de um comando (faltou ; ou aspas)"], ""))
            continue
        e = [re.sub(r"^psql:<stdin>:\d+: ", "", x) for x in erro[str(n)].splitlines()
             if re.search(r"\b(ERROR|FATAL)\b|invalid command|unterminated", x)]
        if sem_ponto_e_virgula(itens[n]["sql"]):
            e.insert(0, "o bloco nao termina com ;")
        if barra_no_meio(itens[n]["sql"]):
            e.insert(0, "um comando \\ no meio do bloco engole o resto quando colado: ponha um por bloco")
        res.append((e, saida.get(str(n), "")))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nivel", choices=NIVEIS)
    ap.add_argument("--aula", type=int)
    ap.add_argument("--mostrar", action="store_true", help="mostra a saida de cada bloco")
    ap.add_argument("--acumulado", action="store_true")
    ap.add_argument("--duas-vezes", action="store_true")
    a = ap.parse_args()

    r = docker("run", "-d", "--rm", "--name", NOME, "--network", "none",
               "-e", "POSTGRES_USER=sudoers", "-e", "POSTGRES_PASSWORD=password",
               "-e", "POSTGRES_DB=liga_sudoers", "--tmpfs", "/var/lib/postgresql/data", IMAGEM)
    if r.returncode:
        sys.exit(r.stderr)
    falhas = avisos = total = 0
    try:
        for _ in range(240):
            if "init process complete" in docker("logs", NOME).stdout and \
               docker("exec", NOME, "pg_isready", "-q", "-U", "sudoers").returncode == 0:
                break
            time.sleep(0.5)
        p = psql("liga_sudoers", (RAIZ / "ddl/liga_sudoers.sql").read_text(encoding="utf-8"))
        if "ERROR" in p.stderr:
            sys.exit("o DDL do curso falhou:\n" + p.stderr)
        psql("postgres", "ALTER DATABASE liga_sudoers RENAME TO modelo")

        def novo():
            psql("postgres", "DROP DATABASE IF EXISTS liga_sudoers WITH (FORCE)")
            q = psql("postgres", "CREATE DATABASE liga_sudoers TEMPLATE modelo")
            if "ERROR" in q.stderr:
                sys.exit(q.stderr)

        novo()
        for nivel in ([a.nivel] if a.nivel else NIVEIS):
            for md in sorted((RAIZ / "aulas" / nivel).glob("aula-*.md")):
                if a.aula and int(re.search(r"(\d+)", md.stem).group(1)) != a.aula:
                    continue
                if not a.acumulado:
                    novo()
                blocos, respostas = ler(md)
                for vez in range(2 if a.duas_vezes else 1):
                    itens = blocos + respostas
                    for it, (erros, saida) in zip(itens, executar("liga_sudoers", itens)):
                        total += 1
                        onde = f"{md.relative_to(RAIZ)}:{it['linha']} [{it['oque']}]" + (" (2a vez)" if vez else "")
                        if it["marca"] == "falha-esperada":
                            if not erros:
                                falhas += 1
                                print(f"❌ {onde}\n     devia falhar e nao falhou")
                        elif erros:
                            falhas += 1
                            print(f"❌ {onde}\n     {erros[0]}")
                        elif re.search(r"^(\(0 rows\)|UPDATE 0|DELETE 0|INSERT 0 0)$", saida, re.M) and it["marca"] != "sem-linhas":
                            avisos += 1
                            print(f"⚠️  {onde}\n     nenhuma linha: {' '.join(it['sql'].split())[:90]}")
                        if a.mostrar:
                            print(f"--- {onde}\n{it['sql']}\n{saida}\n")
    finally:
        docker("stop", "-t", "0", NOME)
    print(f"\n{total} blocos executados: {falhas} com erro, {avisos} sem nenhuma linha.")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
