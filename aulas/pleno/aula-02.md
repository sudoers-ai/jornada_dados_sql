# Aula 2 – SQL Intermediário (JOINs na prática)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`, `notas`

---

## 🔧 Comandos mostrados (comentados)

### 1) Alias em tabelas
Simplifica o código, especialmente em joins longos.

```sql
SELECT p.nome, s.salario
FROM pessoas AS p
INNER JOIN salarios AS s ON p.cpf = s.cpf;
-- "p" e "s" são apelidos para escrever menos.
````

---

### 2) Condição no ON vs WHERE

* **ON:** define como as tabelas se relacionam.
* **WHERE:** filtra o resultado final após o JOIN.

```sql
-- Filtro no ON
SELECT p.nome, s.salario
FROM pessoas p
LEFT JOIN salarios s ON p.cpf = s.cpf AND s.salario > 1000;

-- Filtro no WHERE
SELECT p.nome, s.salario
FROM pessoas p
LEFT JOIN salarios s ON p.cpf = s.cpf
WHERE s.salario > 1000;
```

> Diferença: no ON, todas as pessoas continuam aparecendo (quem não passa no filtro fica
> com salario NULL).
> No WHERE, elimina quem não tem salário ou não passa no filtro.

---

### 3) JOIN de 3 tabelas

Exemplo combinando `pessoas`, `salarios` e `notas`.

```sql
SELECT p.nome, s.salario, n.tentativa1
FROM pessoas p
INNER JOIN salarios s ON p.cpf = s.cpf
INNER JOIN notas n ON p.cpf = n.cpf;
-- Junta dados de 3 tabelas pela coluna cpf.
-- Cada pessoa aparece uma vez por nota; só duas pessoas têm salário e notas.
```

---

### 4) NATURAL JOIN

Une tabelas automaticamente pelas colunas de mesmo nome.
⚠️ Deve ser usado com cuidado, pois pode unir mais colunas do que o esperado.

```sql
SELECT * 
FROM pessoas
NATURAL JOIN salarios;
-- Une pelas colunas com o mesmo nome (aqui, só cpf).
```

---

## 🟡 Exercícios (múltipla escolha)

### 1) Alias

Qual consulta usa alias corretamente?

A)

```sql
SELECT nome, salario
FROM pessoas p
JOIN salarios s ON pessoas.cpf = salarios.cpf;
```

B)

```sql
SELECT p.nome, s.salario
FROM pessoas p
JOIN salarios s ON p.cpf = s.cpf;
```

C)

```sql
SELECT pessoas.nome, salarios.salario
FROM pessoas, salarios;
```

D)

```sql
SELECT nome, salario
FROM p JOIN s ON cpf = cpf;
```

✅ **Resposta:** B

---

### 2) Diferença ON vs WHERE

No LEFT JOIN abaixo, qual consulta mantém pessoas sem salário?

A)

```sql
SELECT p.nome, s.salario
FROM pessoas p
LEFT JOIN salarios s ON p.cpf = s.cpf AND s.salario > 1000;
```

B)

```sql
SELECT p.nome, s.salario
FROM pessoas p
LEFT JOIN salarios s ON p.cpf = s.cpf
WHERE s.salario > 1000;
```

C) Ambas consultas mantêm todas as pessoas.
D) Nenhuma das duas mantém pessoas sem salário.

✅ **Resposta:** A

---

### 3) JOIN com 3 tabelas

Qual consulta combina corretamente pessoas, salários e notas?

A)

```sql
SELECT p.nome, s.salario, n.tentativa1
FROM pessoas p
JOIN salarios s ON p.cpf = s.cpf
JOIN notas n ON p.cpf = n.cpf;
```

B)

```sql
SELECT nome, salario, tentativa1
FROM pessoas, salarios, notas;
```

C)

```sql
SELECT nome, salario, tentativa1
FROM pessoas p
JOIN salarios s, notas n;
```

D)

```sql
SELECT * FROM pessoas p JOIN salarios s JOIN notas n;
```

✅ **Resposta:** A

---

### 4) NATURAL JOIN

O que acontece quando usamos `NATURAL JOIN`?

A) Une tabelas apenas pela coluna `id`.
B) Une tabelas automaticamente por todas as colunas com o mesmo nome.
C) É o mesmo que CROSS JOIN.
D) É o mesmo que FULL JOIN.

✅ **Resposta:** B

---

## 💡 Dicas

* Sempre prefira `JOIN ... ON` ao `NATURAL JOIN`, pois é mais explícito.
* Teste diferenças entre colocar filtros no `ON` e no `WHERE`.
* Com múltiplas tabelas, sempre use **alias** para evitar ambiguidades.

---

## ✔️ Confira a aula 2

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=2 n=pleno
```

```text
Aula 2, Pleno  aulas/pleno/aula-02.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ notas: 22 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=2 n=pleno
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=2 n=pleno
make status
```
