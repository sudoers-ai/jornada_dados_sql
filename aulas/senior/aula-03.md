👉 Nesta aula, **cenários mais práticos** com `UNION`, `INTERSECT` e `EXCEPT`:

* Uso em **subqueries**
* Uso em **CTEs (WITH)**
* Diferença entre `UNION` e `UNION ALL` em tabelas grandes
* Combinações avançadas (EXCEPT dentro de UNION, INTERSECT dentro de CTE)
* Comparações entre conjuntos em colunas diferentes

---

# Aula 3 – SQL Avançado (Operadores de Conjuntos em Cenários Reais)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `notas`, `salarios`

---

## 🔧 Comandos mostrados (comentados)

### 1) UNION em subquery
Juntar CPFs em subconsulta.

```sql
SELECT cpf
FROM (
  SELECT cpf FROM pessoas
  UNION
  SELECT cpf FROM notas
) todos
ORDER BY cpf;
-- Cria uma tabela derivada com todos os CPFs únicos.
-- A linha vazia no fim é o NULL: algumas notas estão sem CPF.
````

---

### 2) INTERSECT em CTE

Usando CTE para organizar lógica.

```sql
WITH comuns AS (
  SELECT cpf FROM pessoas
  INTERSECT
  SELECT cpf FROM notas
)
SELECT * FROM comuns;
-- Lista quem aparece nas duas tabelas.
```

---

### 3) EXCEPT em auditoria

Encontrar notas sem pessoa cadastrada.

```sql
SELECT cpf FROM notas
EXCEPT
SELECT cpf FROM pessoas;
-- CPFs de notas órfãs: um CPF que não existe em pessoas e as notas sem CPF (NULL).
```

---

### 4) UNION vs UNION ALL em performance

```sql
SELECT cpf FROM pessoas
UNION ALL
SELECT cpf FROM notas;
-- Mais rápido, mantém duplicados.
```

```sql
SELECT cpf FROM pessoas
UNION
SELECT cpf FROM notas;
-- Mais lento, elimina duplicados.
```

---

### 5) Combinação complexa

```sql
WITH ativos AS (
  SELECT cpf FROM pessoas
  UNION
  SELECT cpf FROM notas
),
sem_salario AS (
  SELECT cpf FROM ativos
  EXCEPT
  SELECT cpf FROM salarios
)
SELECT * FROM sem_salario;
-- CPFs ativos (pessoas+notas) que não possuem salário.
```

---

## 🔴 Exercícios (múltipla escolha)

### 1) Subquery com UNION

Qual consulta lista os CPFs únicos de `pessoas` e `notas`?

A)

```sql
SELECT cpf
FROM (SELECT cpf FROM pessoas UNION SELECT cpf FROM notas) t;
```

B)

```sql
SELECT cpf FROM pessoas
UNION
SELECT cpf FROM notas;
```

C) Ambas A e B funcionam.
D) Nenhuma das duas.

✅ **Resposta:** C

---

### 2) INTERSECT em CTE

Qual consulta retorna corretamente os CPFs em comum entre `pessoas` e `notas`?

A)

```sql
WITH comuns AS (
  SELECT cpf FROM pessoas
  INTERSECT
  SELECT cpf FROM notas
)
SELECT * FROM comuns;
```

B)

```sql
WITH comuns AS (
  SELECT cpf FROM pessoas
  UNION
  SELECT cpf FROM notas
)
SELECT * FROM comuns;
```

C)

```sql
SELECT * FROM pessoas NATURAL JOIN notas;
```

D)

```sql
SELECT * FROM pessoas FULL JOIN notas;
```

✅ **Resposta:** A

---

### 3) Auditoria com EXCEPT

Queremos CPFs que estão em `notas` mas não em `pessoas`. Qual consulta é correta?

A)

```sql
SELECT cpf FROM notas
EXCEPT
SELECT cpf FROM pessoas;
```

B)

```sql
SELECT cpf FROM pessoas
EXCEPT
SELECT cpf FROM notas;
```

C)

```sql
SELECT cpf FROM notas
INTERSECT
SELECT cpf FROM pessoas;
```

D)

```sql
SELECT cpf FROM notas
WHERE cpf NOT IN (SELECT cpf FROM pessoas);
```

✅ **Resposta:** A
(D não é equivalente: repete o CPF a cada nota e deixa de fora as notas sem CPF.)

---

### 4) Performance UNION vs UNION ALL

Qual é mais rápido em tabelas grandes?

A) O `UNION`, porque elimina duplicados.
B) O `UNION ALL`, porque não precisa eliminar duplicados.
C) Ambos têm a mesma performance.
D) Depende da ordem dos SELECTs.

✅ **Resposta:** B

---

### 5) Combinação avançada

Qual consulta lista os CPFs (pessoas+notas) que não têm salário?

A)

```sql
WITH ativos AS (
  SELECT cpf FROM pessoas
  UNION
  SELECT cpf FROM notas
),
sem_salario AS (
  SELECT cpf FROM ativos
  EXCEPT
  SELECT cpf FROM salarios
)
SELECT * FROM sem_salario;
```

B)

```sql
SELECT cpf FROM pessoas
EXCEPT
SELECT cpf FROM salarios;
```

C)

```sql
SELECT cpf FROM notas
EXCEPT
SELECT cpf FROM salarios;
```

D)

```sql
SELECT cpf FROM pessoas, notas
WHERE cpf NOT IN (SELECT cpf FROM salarios);
```

✅ **Resposta:** A

---

## 💡 Dicas

* Use subqueries ou CTEs para deixar a lógica clara.
* Prefira `UNION ALL` quando não precisar eliminar duplicados (ganho de performance).
* `EXCEPT` é ótimo para auditorias e consistência de dados.
* Sempre verifique a ordem de precedência: `INTERSECT` roda antes de `UNION`.

---

## ✔️ Confira a aula 3

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=3 n=senior
```

```text
Aula 3, Sênior  aulas/senior/aula-03.md

✅ pessoas: 11 linhas, como vieram
✅ notas: 22 linhas, como vieram
✅ salarios: 9 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=3 n=senior
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=3 n=senior
make status
```
