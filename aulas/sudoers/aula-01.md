👉 O **nível Sudoers** não é só “mais difícil”: é sobre **pensar como guardião dos dados** — explorando otimização, análise de planos de execução, modelagem criativa e segurança.

---

# Aula – Nível Sudoers 🛡️

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`

---

## 🔧 Comandos mostrados (comentados)

### 1) EXPLAIN ANALYZE
Entender o plano de execução de uma query.

```sql
EXPLAIN ANALYZE
SELECT * FROM pessoas WHERE dt_nast < '1990-01-01';
-- Executa a consulta e mostra o plano: índices usados, custo estimado e tempo real.
````

---

### 2) Indexação condicional

Criar índice apenas para parte dos dados.

```sql
CREATE INDEX IF NOT EXISTS idx_salario_maior_1000
ON salarios(salario)
WHERE salario > 1000;
-- Índice parcial melhora performance de consultas frequentes.
```

> As tabelas do curso são pequenas: nelas o PostgreSQL costuma ler tudo (`Seq Scan`)
> mesmo quando existe índice. O ganho aparece em tabelas grandes.

---

### 3) CTE materializada (WITH + MATERIALIZED)

Congelar o resultado de uma subconsulta. A palavra `MATERIALIZED` vem **depois** do `AS`.

```sql
WITH maiores AS MATERIALIZED (
  SELECT * FROM pessoas WHERE dt_nast < '1950-01-01'
)
SELECT * FROM maiores WHERE nome LIKE 'A%';
-- Evita reprocessar a subquery.
```

---

### 4) Funções definidas pelo usuário (UDF)

Criar função customizada no PostgreSQL.

```sql
CREATE OR REPLACE FUNCTION maioridade(idade int)
RETURNS text AS $$
BEGIN
  IF idade < 18 THEN
    RETURN 'Menor';
  ELSE
    RETURN 'Maior';
  END IF;
END;
$$ LANGUAGE plpgsql STRICT;

SELECT nome, maioridade(EXTRACT(YEAR FROM AGE(dt_nast))::int) FROM pessoas;
-- Encapsula lógica em função reutilizável.
-- A idade vem de AGE(dt_nast). STRICT: sem data (NULL), o resultado também é NULL.
```

---

### 5) Segurança com RLS (Row Level Security)

Restringir linhas por usuário.

```sql
DROP TABLE IF EXISTS salarios_seguros;

CREATE TABLE salarios_seguros AS
SELECT * FROM salarios;

ALTER TABLE salarios_seguros ENABLE ROW LEVEL SECURITY;

CREATE POLICY apenas_meu_cpf
ON salarios_seguros
FOR SELECT
USING (cpf = current_setting('app.cpf')::bigint);
-- Cada usuário só enxerga suas próprias linhas.
```

> A tabela `salarios_seguros` **não vem com o banco**: ela é criada aqui, para você praticar
> sem mexer nas tabelas do curso. O `DROP TABLE` apaga a de uma vez anterior, então
> dá para refazer este roteiro quantas vezes quiser. Na primeira vez o `psql` avisa
> `table "salarios_seguros" does not exist, skipping`: é normal.
>
> Um `SELECT` seu nessa tabela ainda traz **todas** as linhas: o usuário `sudoers` é
> superusuário e dono da tabela, e o RLS não vale para ele. A regra vale para os
> usuários comuns.

---

### 6) Consultas híbridas (JSON + SQL)

Trabalhar com dados semiestruturados.

Primeiro, crie uma tabela com uma coluna JSON:

```sql
DROP TABLE IF EXISTS pessoas_json;

CREATE TABLE pessoas_json (
    id SERIAL PRIMARY KEY,
    dados JSONB
);

INSERT INTO pessoas_json (dados)
VALUES
    ('{"cpf": "32345678931", "cidade": "Recife", "email": "anne@email.com"}'),
    ('{"cpf": "22345678922", "cidade": "São Paulo", "email": "edgar@email.com"}');
```

> A tabela `pessoas_json` **não vem com o banco**: ela é criada aqui, para você praticar
> sem mexer nas tabelas do curso. O `DROP TABLE` apaga a de uma vez anterior, então
> dá para refazer este roteiro quantas vezes quiser. Na primeira vez o `psql` avisa
> `table "pessoas_json" does not exist, skipping`: é normal.

Agora consulte:

```sql
SELECT dados->>'cpf' AS cpf, dados->>'cidade' AS cidade
FROM pessoas_json;
-- Extrai campos JSON armazenados em coluna.
```

---

## 🟣 Exercícios (múltipla escolha)

### 1) Plano de execução

Como verificar o plano real de uma query?

A) `EXPLAIN SELECT * FROM pessoas;`
B) `EXPLAIN ANALYZE SELECT * FROM pessoas;`
C) `SHOW PLAN SELECT * FROM pessoas;`
D) `DESCRIBE SELECT * FROM pessoas;`

✅ **Resposta:** B

---

### 2) Índice parcial

Qual comando cria índice só para salários maiores que 900?

A)

```sql
CREATE INDEX IF NOT EXISTS idx_salario
ON salarios(salario > 900);
```

B)

```sql
CREATE INDEX IF NOT EXISTS idx_salario_maior_900
ON salarios(salario)
WHERE salario > 900;
```

C)

```sql
CREATE PARTIAL INDEX IF NOT EXISTS idx_salario ON salarios WHERE salario > 900;
```

D)

```sql
INDEX salarios ON salario WHERE salario > 900;
```

✅ **Resposta:** B

---

### 3) CTE materializada

Como garantir que uma subquery seja avaliada só uma vez?

A) `WITH p AS IMMUTABLE (SELECT * FROM pessoas) SELECT nome FROM p;`
B) `WITH p AS MATERIALIZED (SELECT * FROM pessoas) SELECT nome FROM p;`
C) `WITH p AS FIXED (SELECT * FROM pessoas) SELECT nome FROM p;`
D) `WITH p AS ONCE (SELECT * FROM pessoas) SELECT nome FROM p;`

✅ **Resposta:** B

---

### 4) Função customizada

Qual comando define corretamente uma função que retorna "Par" ou "Ímpar"?

A)

```sql
CREATE OR REPLACE FUNCTION par_impar(n int) RETURNS text AS $$
  SELECT CASE WHEN n % 2 = 0 THEN 'Par' ELSE 'Ímpar' END;
$$ LANGUAGE sql;
```

B)

```sql
CREATE OR REPLACE FUNCTION par_impar(n int) RETURNS text
BEGIN
  IF n % 2 = 0 RETURN 'Par'; ELSE RETURN 'Ímpar';
END;
```

C)

```sql
CREATE OR REPLACE FUNCTION par_impar RETURNS text AS 'SELECT ...';
```

D)

```sql
CREATE OR REPLACE PROCEDURE par_impar(n int) LANGUAGE sql;
```

✅ **Resposta:** A

---

### 5) Segurança com RLS

Qual comando ativa Row Level Security em uma tabela?

A) `GRANT RLS ON salarios_seguros;`
B) `ALTER TABLE salarios_seguros ENABLE RLS;`
C) `ALTER TABLE salarios_seguros ENABLE ROW LEVEL SECURITY;`
D) `SET RLS ON salarios_seguros;`

✅ **Resposta:** C

---

### 6) Consultas em JSON

Qual consulta extrai, **como texto**, o campo `email` de uma coluna JSON chamada `dados`?

A) `SELECT dados.email FROM pessoas_json;`
B) `SELECT dados->'email' FROM pessoas_json;`
C) `SELECT dados->>'email' FROM pessoas_json;`
D) `SELECT email(dados) FROM pessoas_json;`

✅ **Resposta:** C

> *Nota:* B também roda, mas devolve o valor como JSON, entre aspas duplas.

---

## 🛡️ Dicas Sudoers

* **Leia planos de execução** antes de otimizar.
* **Índices parciais** e **RLS** são armas poderosas, mas exigem cautela.
* **Funções customizadas** (SQL ou PL/pgSQL) trazem reuso e encapsulamento.
* PostgreSQL lida bem com dados híbridos (JSON + relacional).
* No nível Sudoers, não basta saber rodar queries: é preciso **garantir performance, segurança e manutenibilidade**.

---

## ✔️ Confira a aula 1

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=1 n=sudoers
```

```text
Aula 1, Sudoers  aulas/sudoers/aula-01.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ o índice parcial existe
✅ a função maioridade existe
✅ o RLS está ligado em salarios_seguros, com a política
✅ pessoas_json tem 2 registros
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=1 n=sudoers
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=1 n=sudoers
make status
```
