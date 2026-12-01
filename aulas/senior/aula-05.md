👉 O que você vai ver nesta aula:

* Subqueries no `WHERE`
* `EXISTS` e `NOT EXISTS`
* Comparações com `ALL` e `ANY`
* Ordenação avançada (`NULLS FIRST` / `NULLS LAST`)
* `CASE` dentro do `ORDER BY` para ordenação condicional

---

# Aula 5 – SQL Avançado (WHERE e ORDER BY Avançados)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`

---

## 🔧 Comandos mostrados (comentados)

### 1) Subquery no WHERE
```sql
SELECT cpf, salario
FROM salarios
WHERE salario > (SELECT AVG(salario) FROM salarios);
-- Mostra salários acima da média.
````

---

### 2) EXISTS e NOT EXISTS

```sql
SELECT p.nome
FROM pessoas p
WHERE EXISTS (
  SELECT 1 FROM salarios s WHERE s.cpf = p.cpf
);
-- Pessoas que possuem salário.
```

```sql
SELECT p.nome
FROM pessoas p
WHERE NOT EXISTS (
  SELECT 1 FROM salarios s WHERE s.cpf = p.cpf
);
-- Pessoas sem salário.
```

---

### 3) Comparação com ALL e ANY

```sql
SELECT * FROM salarios
WHERE salario > ALL(SELECT salario FROM salarios WHERE depart = 'Loja');
-- Salários maiores que todos os salários da Loja.
```

```sql
SELECT * FROM salarios
WHERE salario > ANY(SELECT salario FROM salarios WHERE depart = 'Loja');
-- Salários maiores que pelo menos um salário da Loja.
```

---

### 4) Ordenação com NULLS FIRST / NULLS LAST

```sql
SELECT nome, dt_nast
FROM pessoas
ORDER BY dt_nast DESC NULLS LAST;
-- Coloca NULLs no final (sem isso, o DESC os põe no início).
```

```sql
SELECT nome, dt_nast
FROM pessoas
ORDER BY dt_nast ASC NULLS FIRST;
-- Coloca NULLs no início (sem isso, o ASC os põe no final).
```

---

### 5) CASE no ORDER BY

```sql
SELECT nome, idade
FROM (SELECT nome, EXTRACT(YEAR FROM AGE(dt_nast)) AS idade FROM pessoas) p
ORDER BY 
  CASE 
    WHEN idade IS NULL THEN 4
    WHEN idade < 18 THEN 1
    WHEN idade BETWEEN 18 AND 59 THEN 2
    ELSE 3
  END;
-- Ordena por categorias de idade (Menor → Adulto → Sênior). Sem data, vai para o fim.
-- A tabela guarda a data de nascimento; a subquery calcula a idade de hoje.
```

---

## 🔴 Exercícios (múltipla escolha)

### 1) Subquery no WHERE

Qual consulta traz salários acima da média?

A)

```sql
SELECT salario FROM salarios
WHERE salario > (SELECT AVG(salario) FROM salarios);
```

B)

```sql
SELECT salario FROM salarios
WHERE AVG(salario) < salario;
```

C)

```sql
SELECT salario FROM salarios
HAVING salario > AVG(salario);
```

D)

```sql
SELECT salario FROM salarios
WHERE salario > MAX(salario);
```

✅ **Resposta:** A

---

### 2) NOT EXISTS

Como listar pessoas que não possuem salário?

A)

```sql
SELECT p.nome FROM pessoas p
WHERE NOT EXISTS (SELECT 1 FROM salarios s WHERE s.cpf = p.cpf);
```

B)

```sql
SELECT nome FROM pessoas WHERE salario IS NULL;
```

C)

```sql
SELECT * FROM pessoas INTERSECT salarios;
```

D)

```sql
SELECT p.nome FROM pessoas p WHERE p.cpf <> salarios.cpf;
```

✅ **Resposta:** A

---

### 3) ALL vs ANY

O que significa `salario > ALL(...)`?

A) Salário maior que **pelo menos um** da subquery.
B) Salário maior que **todos** da subquery.
C) Salário igual a pelo menos um da subquery.
D) Salário diferente de todos da subquery.

✅ **Resposta:** B

---

### 4) NULLS LAST

Qual consulta ordena da data de nascimento mais recente para a mais antiga e deixa quem está sem data no fim da lista?

A)

```sql
SELECT * FROM pessoas ORDER BY dt_nast DESC NULLS LAST;
```

B)

```sql
SELECT * FROM pessoas ORDER BY dt_nast DESC;
```

C)

```sql
SELECT * FROM pessoas WHERE dt_nast IS NULL;
```

D)

```sql
SELECT * FROM pessoas ORDER BY dt_nast ASC;
```

✅ **Resposta:** A

---

### 5) ORDER BY com CASE

Qual consulta ordena pessoas por categoria de idade, nesta ordem: Adulto (30 a 59) → Sênior (60 ou mais) → Jovem (menos de 30), com quem está sem data no fim?

A)

```sql
SELECT nome, idade
FROM (SELECT nome, EXTRACT(YEAR FROM AGE(dt_nast)) AS idade FROM pessoas) p
ORDER BY CASE
           WHEN idade BETWEEN 30 AND 59 THEN 1
           WHEN idade >= 60 THEN 2
           WHEN idade < 30 THEN 3
           ELSE 4
         END;
```

B)

```sql
SELECT nome, idade
FROM (SELECT nome, EXTRACT(YEAR FROM AGE(dt_nast)) AS idade FROM pessoas) p
ORDER BY idade ASC;
```

C)

```sql
SELECT nome, idade
FROM (SELECT nome, EXTRACT(YEAR FROM AGE(dt_nast)) AS idade FROM pessoas) p
ORDER BY idade DESC;
```

D)

```sql
SELECT nome, idade
FROM (SELECT nome, EXTRACT(YEAR FROM AGE(dt_nast)) AS idade FROM pessoas) p
ORDER BY idade % 3;
```

✅ **Resposta:** A

---

## 💡 Dicas

* Use subqueries para comparações dinâmicas (`> (SELECT AVG(...))`).
* Prefira `NOT EXISTS` a `NOT IN`: em tabelas grandes ele é mais eficiente, e o `NOT IN` não devolve nada se a subquery trouxer um `NULL`. Já `EXISTS` e `IN` costumam empatar no PostgreSQL.
* `ALL` exige que a condição seja verdadeira para todos os valores; `ANY` basta para um.
* `NULLS FIRST/LAST` ajuda a organizar resultados com valores nulos.
* `CASE no ORDER BY` dá flexibilidade para ordenar por categorias personalizadas.

---

## ✔️ Confira a aula 5

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=5 n=senior
```

```text
Aula 5, Sênior  aulas/senior/aula-05.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=5 n=senior
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=5 n=senior
make status
```
