# Aula 5 – SQL Especialista (WHERE e ORDER BY em Cenários Avançados)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`, `notas`

👉 Aqui entram:

* **Window Functions com ORDER BY** (`ROW_NUMBER`, `RANK`, `DENSE_RANK`)
* **Filtros com subqueries correlacionadas em WHERE**
* **Uso de FILTER em agregações**
* **ORDER BY em CTEs**
* **Cláusulas avançadas com DISTINCT ON + ORDER BY**

---

## 🔧 Comandos mostrados (comentados)

### 1) Window Functions com ORDER BY
```sql
SELECT cpf, salario,
       ROW_NUMBER() OVER (ORDER BY salario DESC) AS posicao
FROM salarios;
-- Numera cada linha conforme o salário (ranking).
````

```sql
SELECT id, tentativa1,
       RANK() OVER (ORDER BY tentativa1 DESC) AS ranking,
       DENSE_RANK() OVER (ORDER BY tentativa1 DESC) AS ranking_denso
FROM notas
WHERE tentativa1 IS NOT NULL;
-- RANK deixa "buracos" em empates, DENSE_RANK não.
-- Os salários não têm empate; por isso o exemplo usa as notas.
```

---

### 2) Subquery correlacionada no WHERE

```sql
SELECT cpf, depart, salario
FROM salarios s
WHERE salario > (
  SELECT AVG(salario) FROM salarios WHERE depart = s.depart
);
-- Salários acima da média do seu próprio departamento.
```

---

### 3) Uso de FILTER em agregações

```sql
SELECT 
  COUNT(*) FILTER (WHERE dt_nast < '2000-01-01') AS antes_de_2000,
  COUNT(*) FILTER (WHERE dt_nast >= '2000-01-01') AS de_2000_em_diante
FROM pessoas;
-- Conta por categorias usando filtros no agregador.
-- Quem está sem data (NULL) não entra em nenhuma das duas.
```

---

### 4) ORDER BY em CTE

```sql
WITH top_salarios AS (
  SELECT cpf, salario
  FROM salarios
  ORDER BY salario DESC
  LIMIT 5
)
SELECT * FROM top_salarios;
-- Define um ranking dentro da CTE.
```

---

### 5) DISTINCT ON + ORDER BY

```sql
SELECT DISTINCT ON (depart) cpf, salario, depart
FROM salarios
ORDER BY depart, salario DESC;
-- Retorna apenas 1 linha por departamento (a de maior salário).
```

---

## ⚫ Exercícios (múltipla escolha)

### 1) Window Functions

Qual consulta gera um ranking em que os empatados dividem a mesma posição, sem buracos na numeração?

A) `SELECT id, ROW_NUMBER() OVER (ORDER BY tentativa1 DESC) FROM notas WHERE tentativa1 IS NOT NULL;`
B) `SELECT id, RANK() OVER (ORDER BY tentativa1 DESC) FROM notas WHERE tentativa1 IS NOT NULL;`
C) `SELECT id, DENSE_RANK() OVER (ORDER BY tentativa1 DESC) FROM notas WHERE tentativa1 IS NOT NULL;`
D) `SELECT id, NTILE(2) OVER (ORDER BY tentativa1 DESC) FROM notas WHERE tentativa1 IS NOT NULL;`

✅ **Resposta:** C

---

### 2) Subquery correlacionada

Queremos os salários acima da média do seu próprio departamento. Qual consulta é correta?

A)

```sql
SELECT cpf, salario FROM salarios s
WHERE salario > (SELECT AVG(salario) FROM salarios);
```

B)

```sql
SELECT cpf, salario FROM salarios s
WHERE salario > (SELECT AVG(salario) FROM salarios WHERE depart = s.depart);
```

C)

```sql
SELECT cpf, salario FROM salarios WHERE salario > ALL(SELECT AVG(salario) FROM salarios);
```

D)

```sql
SELECT cpf, salario FROM salarios s
WHERE EXISTS (SELECT AVG(salario) FROM salarios WHERE depart = s.depart);
```

✅ **Resposta:** B

---

### 3) FILTER

Qual consulta conta apenas quem nasceu de 2000 em diante?

A)

```sql
SELECT COUNT(*) FILTER (WHERE dt_nast >= '2000-01-01') FROM pessoas;
```

B)

```sql
SELECT COUNT(dt_nast >= '2000-01-01') FROM pessoas;
```

C)

```sql
SELECT COUNT(*) FROM pessoas WHERE dt_nast >= '2000-01-01' FILTER;
```

D)

```sql
SELECT COUNT(dt_nast) FILTER dt_nast >= '2000-01-01' FROM pessoas;
```

✅ **Resposta:** A

---

### 4) DISTINCT ON

Qual consulta retorna apenas o maior salário de cada departamento?

A)

```sql
SELECT DISTINCT ON (depart) cpf, salario, depart
FROM salarios
ORDER BY depart, salario DESC;
```

B)

```sql
SELECT cpf, salario, depart FROM salarios GROUP BY depart;
```

C)

```sql
SELECT * FROM salarios WHERE salario = MAX(salario) GROUP BY depart;
```

D)

```sql
SELECT cpf, salario FROM salarios ORDER BY depart DESC;
```

✅ **Resposta:** A

---

### 5) ORDER BY em CTE

Qual consulta gera o top 3 salários?

A)

```sql
WITH top3 AS (
  SELECT cpf, salario
  FROM salarios
  ORDER BY salario DESC
  LIMIT 3
)
SELECT * FROM top3;
```

B)

```sql
SELECT cpf, salario FROM salarios LIMIT 3;
```

C)

```sql
SELECT cpf, salario FROM salarios ORDER BY salario ASC LIMIT 3;
```

D)

```sql
SELECT cpf, salario FROM salarios GROUP BY cpf ORDER BY salario DESC;
```

✅ **Resposta:** A

---

## 💡 Dicas

* `ROW_NUMBER`, `RANK` e `DENSE_RANK` trazem diferentes tipos de ranking — saiba quando usar cada um.
* Subqueries correlacionadas no `WHERE` são poderosas, mas podem ser custosas em bases grandes.
* `FILTER` simplifica agregações condicionais.
* `DISTINCT ON` (PostgreSQL) é ótimo para pegar “o primeiro de cada grupo” sem precisar de window functions.
* Sempre use **CTEs com ORDER BY + LIMIT** para criar subconjuntos prontos para análise.

---

## ✔️ Confira a aula 5

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=5 n=especialista
```

```text
Aula 5, Especialista  aulas/especialista/aula-05.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ notas: 22 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=5 n=especialista
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=5 n=especialista
make status
```
