# -*- coding: utf-8 -*-
"""
Testa o `make conferir` e o `make feito`/`make status`, aula por aula.

Ferramenta de quem MANTEM o repositorio. Sobe um container descartavel e, para
cada aula de cada nivel:

    1. banco recem-criado: todo item "deixa" tem que dar ❌;
    2. depois so do primeiro bloco da aula: mostra quais itens ja passam (so
       deve acontecer com item que confere a propria preparacao);
    3. depois da aula inteira, uma e duas vezes: tudo ✅;
    4. o titulo citado em cada ❌ tem que existir no roteiro;
    5. a saida do conferir mostrada no roteiro tem que ser a de verdade;
    6. quem esquece o WHERE de um UPDATE ou DELETE tem que receber ❌, tambem quando
       o WHERE e o que liga duas tabelas ou o que fica dentro de uma CTE.

No fim, sem Docker e sem banco, o make tem que explicar em portugues o que fazer; e, se
o banco morrer enquanto sobe, tem que mandar ver o make logs.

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


def linhas(t):
    return [" ".join(l.split()) for l in t.splitlines() if l.strip()]


def sem_where(sql):
    """O mesmo UPDATE/DELETE simples sem o WHERE; None se o bloco nao for desse tipo."""
    if not re.match(r"(UPDATE|DELETE)\b", sql) or re.search(r"\b(USING|LIMIT)\b|^FROM", sql, re.M):
        return None
    novo_sql = re.sub(r"\nWHERE[^;]*;", ";", sql, count=1)
    return novo_sql if novo_sql != sql else None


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
                mostrada = re.search(rf"```text\n(\s*Aula {e}, .*?)```", md.read_text(encoding="utf-8"), re.S)
                exigir(mostrada and linhas(mostrada[1]) == linhas(s),
                       f"{n} aula {e}: a saida do conferir no roteiro nao e a de verdade: {s}")
                for i, b in enumerate(blocos):
                    errado = sem_where(b["sql"]) if deixa else None
                    if errado:
                        novo()
                        r.executar("liga_sudoers", blocos[:i] + [dict(b, sql=errado)] + blocos[i + 1:])
                        c, s = script("conferir", str(e), n)
                        exigir(c == 1 and "Esqueceu o WHERE" in s,
                               f"{n} aula {e}: aprova quem esqueceu o WHERE da linha {b['linha']}")
        # a particao que a aula manda apagar
        novo()
        blocos, _ = r.ler(RAIZ / "aulas/especialista/aula-08.md")
        r.executar("liga_sudoers", [b for b in blocos if "DROP TABLE logs_2023;" not in b["sql"]])
        c, s = script("conferir", "8", "especialista")
        exigir(c == 1, "especialista aula 8: aprova quem nao apagou a particao logs_2023")
        # WHERE que o sem_where() nao alcanca: o do UPDATE ... FROM e o de dentro da CTE
        blocos, _ = r.ler(RAIZ / "aulas/especialista/aula-07.md")
        for trecho in ("\nWHERE e.produto_id = v.produto_id", "\n    WHERE status = 'PENDENTE'"):
            exigir(sum(trecho in b["sql"] for b in blocos) == 1, f"especialista aula 7: sumiu o trecho {trecho!r}")
            novo()
            r.executar("liga_sudoers", [dict(b, sql=b["sql"].replace(trecho, "")) for b in blocos])
            c, s = script("conferir", "7", "especialista")
            exigir(c == 1 and s.count("❌") == 1 and "Esqueceu o WHERE" in s,
                   f"especialista aula 7: aprova quem esqueceu {trecho.strip()}: {s}")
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
    morto = f"{r.NOME}_morto"
    for caso, inicio, comando in (
            # ja estava morto quando o make subir comecou a esperar (DC=true: nao chama o compose)
            ("make subir", ["--entrypoint", "false", r.IMAGEM], ["make", "subir", "DC=true"]),
            # morre no meio da espera
            ("a espera", ["--health-cmd", "false", "--health-interval", "1s", "--health-retries", "100",
                          "--entrypoint", "sleep", r.IMAGEM, "6"], ["bash", "scripts/conferir.sh", "0"])):
        r.docker("run", "-d", "--name", morto, "--network", "none", *inicio)
        try:
            p = subprocess.run(comando, cwd=RAIZ, env=dict(AMBIENTE, CONTAINER=morto), capture_output=True, text=True)
            s = semcor(p.stdout + p.stderr)
            exigir(p.returncode and "make logs" in s and "make subir" not in s,
                   f"banco que morre ({caso}) nao manda ver o make logs: {s}")
        finally:
            r.docker("rm", "-f", morto)
    for alvo, extra, frase in (("subir", {"DOCKER_HOST": "unix:///nao/existe"}, "O Docker não está respondendo"),
                               ("psql", {"DOCKER_HOST": "unix:///nao/existe"}, "O Docker não está respondendo"),
                               ("psql", {}, "Rode: make subir"),
                               ("limpar", {"DOCKER_HOST": "unix:///nao/existe"}, "O Docker não está respondendo")):
        p = subprocess.run(["make", alvo], cwd=RAIZ, env=dict(AMBIENTE, **extra), capture_output=True, text=True)
        exigir(p.returncode and frase in p.stdout, f"make {alvo} nao explica o que fazer: {p.stdout}{p.stderr}")
    for arquivo, errado in (("README.md", "`!` → Fatorial"), ("aulas/junior/aula-03.md", "no MySQL não é suportado"),
                            ("aulas/junior/aula-03.md", "não é implementado no MySQL")):
        exigir(errado not in (RAIZ / arquivo).read_text(encoding="utf-8"), f"{arquivo}: erro de fato: {errado}")
    titulos = re.findall(r"^## .*$", (RAIZ / "README.md").read_text(encoding="utf-8"), re.M)
    exigir(len(titulos) == len(set(titulos)), "README.md: secao repetida")
    print(f"\n{total} itens conferidos nas 40 aulas; {len(problemas)} problema(s).")
    sys.exit(1 if problemas else 0)


if __name__ == "__main__":
    main()
