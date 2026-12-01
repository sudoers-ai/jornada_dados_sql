# -*- coding: utf-8 -*-
"""
Testa o `make conferir` e o `make feito`/`make status`, aula por aula.

Ferramenta de quem MANTEM o repositorio. Sobe um container descartavel e, para
cada aula de cada nivel:

    1. banco recem-criado: todo item "deixa" tem que dar ❌;
    2. depois so do primeiro bloco da aula: mostra quais itens ja passam (so
       deve acontecer com item que confere a propria preparacao);
    3. depois da aula inteira, uma e duas vezes: tudo ✅;
    4. o titulo citado em cada ❌ tem que existir no roteiro.

Uso:  python3 tests/conferir_aulas.py
"""
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rodar_aulas as r  # noqa: E402

RAIZ = r.RAIZ
r.NOME = f"conferir_aulas_sql_{os.getpid()}"
PROGRESSO = tempfile.mktemp(prefix="progresso_")
AMBIENTE = dict(os.environ, CONTAINER=r.NOME, PROGRESSO=PROGRESSO)
problemas = []


def semcor(t):
    return re.sub(r"\x1b\[[0-9;]*m", "", t)


def script(nome, *args):
    p = subprocess.run(["bash", f"scripts/{nome}.sh", *args], cwd=RAIZ, env=AMBIENTE,
                       capture_output=True, text=True)
    return p.returncode, semcor(p.stdout + p.stderr)


def novo():
    r.psql("postgres", "DROP DATABASE IF EXISTS liga_sudoers WITH (FORCE)")
    r.psql("postgres", "CREATE DATABASE liga_sudoers TEMPLATE modelo")


def exigir(cond, texto):
    if not cond:
        problemas.append(texto)
        print("❌", texto)


def main():
    itens = {}
    for l in (RAIZ / "scripts/aulas.txt").read_text(encoding="utf-8").splitlines():
        if l and not l.startswith("#"):
            nivel, aula, tipo, texto, sql, secao = l.split("|", 5) if l.count("|") == 5 else ("", "", "", l, "", "")
            exigir(nivel in r.NIVEIS and tipo in ("usa", "deixa"), f"linha invalida em aulas.txt: {l[:80]}")
            itens.setdefault((nivel, int(aula or 0)), []).append((tipo, texto, sql, secao))
    for (n, e), lista in itens.items():
        titulos = [re.sub(r"^[^\w]+", "", t).strip() for t in
                   re.findall(r"^#{2,4} (.*)$", (RAIZ / f"aulas/{n}/aula-{e:02d}.md").read_text(encoding="utf-8"), re.M)]
        for tipo, texto, _, secao in lista:
            exigir(tipo == "usa" or secao in titulos, f"{n} aula {e}: titulo inexistente no roteiro: {secao}")

    r.docker("run", "-d", "--rm", "--name", r.NOME, "--network", "none", "-e", "POSTGRES_USER=sudoers",
             "-e", "POSTGRES_PASSWORD=x", "-e", "POSTGRES_DB=liga_sudoers", "--tmpfs", "/var/lib/postgresql/data", r.IMAGEM)
    try:
        while "init process complete" not in r.docker("logs", r.NOME).stdout or \
                r.docker("exec", r.NOME, "pg_isready", "-q").returncode:
            time.sleep(0.5)
        r.psql("liga_sudoers", (RAIZ / "ddl/liga_sudoers.sql").read_text(encoding="utf-8"))
        r.psql("postgres", "ALTER DATABASE liga_sudoers RENAME TO modelo")
        novo()
        c, s = script("conferir", "0")
        exigir(c == 0 and s.count("✅") == 10, f"e=0 num banco novo: {s}")
        total = 0
        for n in r.NIVEIS:
            for e in range(1, 9):
                deixa = [x for x in itens.get((n, e), []) if x[0] == "deixa"]
                exigir((n, e) in itens, f"{n} aula {e}: sem nenhuma conferencia em aulas.txt")
                md = RAIZ / f"aulas/{n}/aula-{e:02d}.md"
                blocos, respostas = r.ler(md)
                novo()
                c, s = script("conferir", str(e), n)
                for _, texto, _, _ in deixa:
                    total += 1
                    exigir(f"❌ {texto}" in s, f"{n} aula {e}: passou sem fazer nada: {texto}")
                exigir(c == (1 if deixa else 0), f"{n} aula {e}: saida {c} num banco novo")
                if deixa:
                    r.executar("liga_sudoers", blocos[:1])
                    _, s = script("conferir", str(e), n)
                    for _, texto, _, _ in deixa:
                        if f"✅ {texto}" in s:
                            print(f"   {n} aula {e}: ja passa so com o 1o bloco: {texto}")
                novo()
                for vez in (1, 2):
                    r.executar("liga_sudoers", blocos + respostas)
                    c, s = script("conferir", str(e), n)
                    exigir(c == 0 and "❌" not in s, f"{n} aula {e} feita {vez}x: {s}")
        # dados do curso alterados
        novo()
        r.psql("liga_sudoers", "UPDATE salarios SET salario = 1 WHERE depart = 'RH'; DROP TABLE pares;")
        c, s = script("conferir", "0")
        exigir(c == 1 and "salarios está diferente" in s and "pares não existe" in s, f"tabela alterada: {s}")
        c, s = script("status")
        exigir("salarios" in s and "pares" in s, f"status com tabela alterada: {s}")
        # marcas
        novo()
        for args, esperado in ((("marcar", "1", "junior"), 0), (("marcar", "1", "Júnior"), 0), (("marcar", "9", "junior"), 1),
                               (("marcar", "", ""), 1), (("marcar", "2", "xyz"), 1), (("marcar", "2", ""), 0)):
            c, s = script("feito", *args)
            exigir(c == esperado, f"feito {args}: saida {c}: {s}")
        exigir(open(PROGRESSO).read() == "junior 1\njunior 2\n", "marcas repetidas no .progresso")
        _, s = script("status")
        exigir("próxima: aula 3, Júnior" in s, f"status depois de 2 marcas: {s}")
        script("feito", "desmarcar", "2", "junior")
        _, s = script("status")
        exigir("próxima: aula 2, Júnior" in s, f"status depois de desmarcar: {s}")
        for e in range(1, 9):
            script("feito", "marcar", str(e), "junior")
        _, s = script("status")
        exigir("próxima: aula 1, Pleno" in s, f"status com o Junior completo: {s}")
        script("feito", "marcar", "3", "senior")
        _, s = script("status")
        exigir("próxima: aula 1, Sênior" in s, f"status no meio do Senior: {s}")
        for n in r.NIVEIS:
            for e in range(1, 9):
                script("feito", "marcar", str(e), n)
        _, s = script("status")
        exigir("Parabéns" in s, f"status com tudo feito: {s}")
        for args in (("9",), ("",), ("x",), ("6", "xyz")):
            c, s = script("conferir", *args)
            exigir(c == 1 and ("uso:" in s or "nível desconhecido" in s), f"conferir {args}: {c} {s}")
    finally:
        r.docker("stop", "-t", "0", r.NOME)
        if os.path.exists(PROGRESSO):
            os.remove(PROGRESSO)
    c, s = script("conferir", "0")
    exigir(c == 1 and "fora do ar" in s, f"conferir com o banco fora do ar: {c} {s}")
    c, s = script("status")
    exigir(c == 0 and "fora do ar" in s and "make subir" in s, f"status com o banco fora do ar: {c} {s}")
    print(f"\n{total} itens conferidos nas 40 aulas; {len(problemas)} problema(s).")
    sys.exit(1 if problemas else 0)


if __name__ == "__main__":
    main()
