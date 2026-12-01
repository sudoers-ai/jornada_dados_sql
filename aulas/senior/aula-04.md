👉 O que você vai ver nesta aula:

* **Operadores bitwise** (`&`, `|`, `#`, `~`, `<<`, `>>`)
* **Regex no PostgreSQL** (`~`, `~*`, `!~`, `!~*`)
* **Uso avançado de booleanos com subqueries**
* **Concatenação + COALESCE** (lidar com `NULL`)
* **Expressões complexas em CTEs** para filtros

---

# Aula 4 – SQL Avançado (Operadores Avançados)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`, `notas`

---

## 🔧 Comandos mostrados (comentados)

### 1) Operadores bitwise
```sql
SELECT cpf, salario,
       salario::int & 1   AS bit_and,
       salario::int | 2   AS bit_or,
       salario::int << 1  AS shift_left
FROM salarios;
-- Manipula bits do valor numérico.
-- Só existem para números inteiros; o ::int arredonda o salário.
````

---

### 2) Regex em filtros

```sql
SELECT * FROM pessoas
WHERE nome ~ '^A.*r$';
-- Nomes que começam com "A" e terminam com "r".
```

```sql
SELECT * FROM pessoas
WHERE nome !~* 'sidney';
-- Exclui nomes que contenham "sidney" (case-insensitive: "Sidney" também sai).
```

---

### 3) Booleanos com subquery

```sql
SELECT * FROM pessoas p
WHERE EXISTS (
  SELECT 1 FROM salarios s WHERE s.cpf = p.cpf AND s.salario > 1000
);
-- Pessoas que possuem salário acima de 1000.
```

---

### 4) Concatenação com COALESCE

```sql
SELECT nome || ' - ' || COALESCE(sexo, 'Sexo não informado') AS descricao
FROM pessoas;
-- Substitui NULL por frase padrão (aqui, só em Facebookson de Oliveira).
```

---

### 5) Expressões em CTE

```sql
WITH medias AS (
  SELECT id, (tentativa1 + tentativa2) / 2.0 AS media
  FROM notas
)
SELECT * FROM medias
WHERE media >= 7;
-- Usa operadores aritméticos dentro de CTE.
-- Dividir por 2.0 (e não 2) mantém a parte decimal da média.
```

---

## 🔴 Exercícios (múltipla escolha)

### 1) Operadores bitwise

O que faz `salario::int & 1`?

A) Retorna o valor do salário multiplicado por 1.
B) Verifica se o último bit do salário, convertido em inteiro, é 1 (par/ímpar).
C) Soma 1 ao valor de `salario`.
D) Converte salário em texto.

✅ **Resposta:** B

---

### 2) Regex

Qual consulta encontra nomes que começam com "J"?

A)

```sql
SELECT * FROM pessoas WHERE nome LIKE 'J%';
```

B)

```sql
SELECT * FROM pessoas WHERE nome ~ '^J';
```

C) Ambas A e B.
D) Nenhuma das duas.

✅ **Resposta:** C

---

### 3) Subquery com EXISTS

Qual consulta traz pessoas que possuem salário maior que 900?

A)

```sql
SELECT * FROM pessoas p
WHERE EXISTS (
  SELECT 1 FROM salarios s WHERE s.cpf = p.cpf AND s.salario > 900
);
```

B)

```sql
SELECT * FROM pessoas
WHERE salario > 900;
```

C)

```sql
SELECT * FROM pessoas p
WHERE p.cpf IN (SELECT cpf FROM salarios);
```

D)

```sql
SELECT * FROM pessoas
INTERSECT
SELECT * FROM salarios WHERE salario > 900;
```

✅ **Resposta:** A

---

### 4) COALESCE

Qual consulta substitui o `NULL` de `sexo` por "Não informado"?

A)

```sql
SELECT COALESCE(sexo, 'Não informado') FROM pessoas;
```

B)

```sql
SELECT NVL(sexo, 'Não informado') FROM pessoas;
```

C)

```sql
SELECT sexo OR 'Não informado' FROM pessoas;
```

D)

```sql
SELECT IFNULL(sexo, 'Não informado') FROM pessoas;
```

✅ **Resposta:** A
(*Obs:* `NVL` é do Oracle, `IFNULL` é do MySQL.)

---

### 5) CTE com operadores

Qual consulta calcula a média das notas e traz apenas quem tem média >= 8?

A)

```sql
WITH medias AS (
  SELECT id, (tentativa1 + tentativa2) / 2.0 AS media
  FROM notas
)
SELECT * FROM medias WHERE media >= 8;
```

B)

```sql
SELECT id, (tentativa1 + tentativa2) / 2.0 AS media
FROM notas WHERE media >= 8;
```

C)

```sql
SELECT id, media FROM notas
WHERE tentativa1 + tentativa2 / 2.0 >= 8;
```

D)

```sql
SELECT id FROM notas HAVING (tentativa1 + tentativa2) / 2.0 >= 8;
```

✅ **Resposta:** A

---

## 💡 Dicas

* **Bitwise** é útil em flags e permissões.
* **Regex** traz flexibilidade de filtros além do `LIKE`.
* **EXISTS** e `IN` com subquery costumam ter o mesmo desempenho no PostgreSQL. A diferença está na negação: prefira `NOT EXISTS`, porque o `NOT IN` não devolve nada se a subquery trouxer um `NULL`.
* **COALESCE** é essencial para evitar valores nulos em relatórios.
* Sempre use **CTEs** para organizar expressões complexas.

---

## ✔️ Confira a aula 4

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=4 n=senior
```

```text
Aula 4, Sênior  aulas/senior/aula-04.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ notas: 22 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=4 n=senior
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=4 n=senior
make status
```
