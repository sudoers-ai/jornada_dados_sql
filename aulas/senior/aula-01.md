👉 O que você vai ver nesta aula:

* **Subqueries no `WHERE` e `SELECT`**
* **CTEs (`WITH`)**
* **CASE aninhado**
* **Funções de string (UPPER, LOWER, SUBSTRING, CONCAT)**
* **Uso criativo de CAST em condições**

---

# Aula 1 – SQL Avançado (Subqueries, CTEs e Funções de String)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`

---

## 🔧 Comandos mostrados (comentados)

### 1) Subquery no WHERE
Verificar se uma pessoa tem salário registrado.

```sql
SELECT * 
FROM pessoas 
WHERE cpf IN (SELECT cpf FROM salarios);
-- Traz apenas pessoas que possuem salário associado.
````

---

### 2) Subquery no SELECT

Trazer o salário de cada pessoa diretamente no SELECT.

```sql
SELECT p.nome,
       (SELECT s.salario 
        FROM salarios s 
        WHERE s.cpf = p.cpf) AS salario
FROM pessoas p;
-- Adiciona coluna "salario" consultando outra tabela.
-- Quem não tem salário (um dos registros de Sidney) aparece com a coluna vazia (NULL).
```

---

### 3) CTE – Common Table Expression

Organizar consultas mais complexas.

```sql
WITH antigos AS (
  SELECT * FROM pessoas WHERE dt_nast < '1990-01-01'
)
SELECT nome, dt_nast FROM antigos;
-- CTE 'antigos' funciona como tabela temporária.
```

---

### 4) CASE aninhado

Combina várias regras em cascata.

```sql
SELECT nome,
       CASE 
         WHEN idade IS NULL THEN 'Sem data'
         WHEN idade < 18 THEN 'Menor'
         WHEN idade BETWEEN 18 AND 29 THEN 'Jovem Adulto'
         WHEN idade BETWEEN 30 AND 59 THEN 'Adulto'
         ELSE 'Sênior'
       END AS faixa
FROM (
  SELECT nome, EXTRACT(YEAR FROM AGE(dt_nast)) AS idade
  FROM pessoas
) p;
-- Classificação avançada por faixas etárias.
```

> A tabela guarda a data de nascimento, então a subquery calcula a idade de hoje. O
> primeiro `WHEN` é necessário: sem ele, quem está sem data cairia no `ELSE` e viraria
> 'Sênior', porque nenhuma comparação com `NULL` é verdadeira.

---

### 5) Funções de string

Manipular nomes.

```sql
SELECT UPPER(nome) AS nome_maiusculo,
       LOWER(nome) AS nome_minusculo,
       SUBSTRING(nome,1,3) AS iniciais,
       CONCAT(nome, ' - Liga Sudoers') AS nome_custom
FROM pessoas;
-- Explora transformação de strings.
```

---

### 6) CAST em condições

Comparar numérico como string.

```sql
SELECT * 
FROM salarios
WHERE CAST(salario AS text) LIKE '9%';
-- Encontra salários que começam com "9" (ex.: 908.99, 909.12).
```

---

## 🔴 Exercícios (múltipla escolha)

### 1) Pessoas que possuem salário

Qual consulta retorna apenas pessoas com salário?

A)

```sql
SELECT * FROM pessoas 
WHERE cpf IN (SELECT cpf FROM salarios);
```

B)

```sql
SELECT * FROM pessoas 
WHERE cpf = ALL (salarios.cpf);
```

C)

```sql
SELECT * FROM pessoas 
JOIN salarios;
```

D)

```sql
SELECT * FROM pessoas 
WHERE salario IS NOT NULL;
```

✅ **Resposta:** A

---

### 2) Salário no SELECT

Qual consulta insere o salário de cada pessoa diretamente no SELECT?

A)

```sql
SELECT p.nome,
       (SELECT s.salario FROM salarios s WHERE s.cpf = p.cpf) AS salario
FROM pessoas p;
```

B)

```sql
SELECT p.nome, salarios.salario
FROM pessoas p;
```

C)

```sql
SELECT nome, salario FROM pessoas, salarios;
```

D)

```sql
SELECT nome, salario FROM pessoas NATURAL JOIN salarios;
```

✅ **Resposta:** A
(D também traz salários, mas por um JOIN, e deixa de fora quem não tem salário.)

---

### 3) CTE para nascidos antes de 1990

Qual consulta usa CTE corretamente?

A)

```sql
WITH antigos AS (
  SELECT * FROM pessoas WHERE dt_nast < '1990-01-01'
)
SELECT nome, dt_nast FROM antigos;
```

B)

```sql
SELECT * FROM antigos;
WITH antigos AS (SELECT * FROM pessoas WHERE dt_nast < '1990-01-01');
```

C)

```sql
WITH (antigos) SELECT * FROM pessoas WHERE dt_nast < '1990-01-01';
```

D)

```sql
CREATE TEMP antigos AS SELECT * FROM pessoas WHERE dt_nast < '1990-01-01';
```

✅ **Resposta:** A

---

### 4) Classificação avançada de idade

Qual consulta está correta? (Em todas, a subquery calcula a idade.)

A)

```sql
SELECT nome,
CASE 
  WHEN idade IS NULL THEN 'Sem data'
  WHEN idade < 18 THEN 'Menor'
  WHEN idade BETWEEN 18 AND 29 THEN 'Jovem Adulto'
  WHEN idade BETWEEN 30 AND 59 THEN 'Adulto'
  ELSE 'Sênior'
END AS faixa
FROM (SELECT nome, EXTRACT(YEAR FROM AGE(dt_nast)) AS idade FROM pessoas) p;
```

B)

```sql
SELECT nome,
SWITCH(idade < 18,'Menor','Adulto','Sênior')
FROM (SELECT nome, EXTRACT(YEAR FROM AGE(dt_nast)) AS idade FROM pessoas) p;
```

C)

```sql
SELECT nome,
IF idade < 18 THEN 'Menor' ELSE 'Adulto'
FROM (SELECT nome, EXTRACT(YEAR FROM AGE(dt_nast)) AS idade FROM pessoas) p;
```

D)

```sql
SELECT nome, idade > 18 ? 'Adulto' : 'Menor'
FROM (SELECT nome, EXTRACT(YEAR FROM AGE(dt_nast)) AS idade FROM pessoas) p;
```

✅ **Resposta:** A

---

### 5) Nome em maiúsculas

Qual consulta retorna todos os nomes em letras maiúsculas?

A) `SELECT UPPER(nome) FROM pessoas;`
B) `SELECT nome TOUPPER FROM pessoas;`
C) `SELECT MAIUSCULO(nome) FROM pessoas;`
D) `SELECT UPPERCASE(nome) FROM pessoas;`

✅ **Resposta:** A

---

### 6) Salários que começam com “9”

Como encontrar salários que iniciam com o dígito 9?

A)

```sql
SELECT * FROM salarios WHERE CAST(salario AS text) LIKE '9%';
```

B)

```sql
SELECT * FROM salarios WHERE salario LIKE '9%';
```

C)

```sql
SELECT * FROM salarios WHERE salario = 9*;
```

D)

```sql
SELECT * FROM salarios WHERE salario LIKE 9;
```

✅ **Resposta:** A

---

## 💡 Dicas finais

* Subqueries no `SELECT` podem enriquecer os resultados, mas cuidado com performance.
* CTEs (`WITH`) deixam o código mais legível que subconsultas aninhadas.
* `CASE` pode ser expandido em várias condições, funciona como “if-else” dentro da query.
* Funções de string são essenciais para limpeza e padronização de dados.
* `CAST` abre muitas possibilidades de comparação e transformação.

---

## ✔️ Confira a aula 1

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=1 n=senior
```

```text
Aula 1, Sênior  aulas/senior/aula-01.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=1 n=senior
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=1 n=senior
make status
```
