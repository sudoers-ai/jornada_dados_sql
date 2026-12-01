👉 O que você vai ver nesta aula:

* **SELF JOIN** (tabela com ela mesma)
* **FULL OUTER JOIN + filtro de exclusão** (encontrar registros que não batem)
* **JOIN com subquery (tabela derivada)**
* **USING** (atalho em colunas com o mesmo nome)
* **JOINs encadeados com mais lógica**

---

# Aula 2 – SQL Avançado (JOINs avançados)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `notas`, `salarios`

---

## 🔧 Comandos mostrados (comentados)

### 1) SELF JOIN
Comparar registros da mesma tabela.

```sql
SELECT p1.nome AS pessoa1, p2.nome AS pessoa2
FROM pessoas p1
JOIN pessoas p2 ON p1.cpf <> p2.cpf;
-- Compara pessoas entre si (ex.: pares diferentes).
````

---

### 2) FULL OUTER JOIN + filtro

Encontrar registros que não possuem correspondência em nenhuma das tabelas.

```sql
SELECT p.nome, s.salario
FROM pessoas p
FULL JOIN salarios s ON p.cpf = s.cpf
WHERE p.cpf IS NULL OR s.cpf IS NULL;
-- Mostra apenas "descasados" (quem tem pessoa sem salário e salário sem pessoa).
-- Neste banco sobra uma linha: um dos registros de Sidney, sem salário.
```

---

### 3) JOIN com subquery

Criar uma tabela derivada e juntar com ela.

```sql
SELECT p.nome, t.salario
FROM pessoas p
JOIN (
    SELECT cpf, salario 
    FROM salarios 
    WHERE salario > 1000
) t ON p.cpf = t.cpf;
-- Junta pessoas apenas com salários acima de 1000.
```

---

### 4) USING

Atalho quando a coluna tem o mesmo nome nas duas tabelas.

```sql
SELECT p.nome, s.salario
FROM pessoas p
JOIN salarios s USING (cpf);
-- Evita escrever ON p.cpf = s.cpf.
```

---

### 5) JOIN encadeado

Combinar várias tabelas de forma explícita.

```sql
SELECT p.nome, n.tentativa1, s.salario
FROM pessoas p
LEFT JOIN notas n USING (cpf)
LEFT JOIN salarios s USING (cpf);
-- Reúne informações de 3 tabelas.
-- Quem tem várias notas aparece uma vez para cada nota.
```

---

## 🔴 Exercícios (múltipla escolha)

### 1) SELF JOIN

Qual consulta faz um SELF JOIN em `pessoas`?

A)

```sql
SELECT p1.nome, p2.nome
FROM pessoas p1
JOIN pessoas p2 ON p1.cpf <> p2.cpf;
```

B)

```sql
SELECT p.nome, p.nome
FROM pessoas p;
```

C)

```sql
SELECT * FROM pessoas SELF JOIN pessoas;
```

D)

```sql
SELECT p1.nome, p2.nome
FROM pessoas p1, pessoas p2;
```

✅ **Resposta:** A
(D também roda, mas sem condição de join, vira CROSS JOIN.)

---

### 2) FULL OUTER JOIN + filtro

Como listar apenas quem **não tem correspondência** entre `pessoas` e `salarios`?

A)

```sql
SELECT p.nome, s.salario
FROM pessoas p
FULL JOIN salarios s ON p.cpf = s.cpf
WHERE p.cpf IS NULL OR s.cpf IS NULL;
```

B)

```sql
SELECT p.nome, s.salario
FROM pessoas p
FULL JOIN salarios s ON p.cpf = s.cpf;
```

C)

```sql
SELECT p.nome, s.salario
FROM pessoas p
RIGHT JOIN salarios s ON p.cpf = s.cpf;
```

D)

```sql
SELECT * FROM pessoas MINUS salarios;
```

✅ **Resposta:** A

---

### 3) JOIN com subquery

Qual consulta junta pessoas apenas com salários acima de 900?

A)

```sql
SELECT p.nome, t.salario
FROM pessoas p
JOIN (SELECT cpf, salario FROM salarios WHERE salario > 900) t
ON p.cpf = t.cpf;
```

B)

```sql
SELECT p.nome, s.salario
FROM pessoas p, salarios s
WHERE s.salario > 900;
```

C)

```sql
SELECT nome, salario FROM pessoas NATURAL JOIN salarios;
```

D)

```sql
SELECT nome, salario FROM salarios WHERE salario > 900;
```

✅ **Resposta:** A

---

### 4) USING

Qual consulta está correta ao usar USING na coluna `cpf`?

A)

```sql
SELECT p.nome, s.salario
FROM pessoas p
JOIN salarios s USING (cpf);
```

B)

```sql
SELECT nome, salario FROM pessoas JOIN salarios ON cpf;
```

C)

```sql
SELECT nome, salario FROM pessoas USING salarios(cpf);
```

D)

```sql
SELECT nome, salario FROM pessoas NATURAL JOIN salarios(cpf);
```

✅ **Resposta:** A

---

### 5) JOIN encadeado

Qual consulta combina `pessoas`, `notas` e `salarios`, **mantendo todas as pessoas**?

A)

```sql
SELECT p.nome, n.tentativa1, s.salario
FROM pessoas p
LEFT JOIN notas n USING (cpf)
LEFT JOIN salarios s USING (cpf);
```

B)

```sql
SELECT * FROM pessoas, notas, salarios;
```

C)

```sql
SELECT nome, tentativa1, salario FROM pessoas FULL JOIN notas FULL JOIN salarios;
```

D)

```sql
SELECT nome, tentativa1, salario FROM pessoas NATURAL JOIN notas NATURAL JOIN salarios;
```

✅ **Resposta:** A

---

## 💡 Dicas

* Use **SELF JOIN** quando precisar comparar registros da mesma tabela.
* **FULL OUTER JOIN + filtro** é ótimo para auditoria e checar inconsistências.
* **Subqueries no JOIN** ajudam a pré-filtrar dados antes de combinar.
* **USING** economiza escrita, mas só funciona quando a coluna tem o mesmo nome.

---

## ✔️ Confira a aula 2

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=2 n=senior
```

```text
Aula 2, Sênior  aulas/senior/aula-02.md

✅ pessoas: 11 linhas, como vieram
✅ notas: 22 linhas, como vieram
✅ salarios: 9 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=2 n=senior
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=2 n=senior
make status
```
