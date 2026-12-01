### Tema: Operadores em SQL (Aritméticos, Booleanos, Concatenação)

---
# Aula 4 – SQL Iniciante (Operadores Básicos)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`, `notas`

---

##  Comandos mostrados (com explicações)

### 1) Operadores aritméticos simples
Permite fazer cálculos diretamente na consulta.

```sql
SELECT cpf, salario, salario * 0.1 AS bonus
FROM salarios;
-- Calcula 10% de bônus sobre o salário.
````

---

### 2) Soma de notas

Útil para ver o total de pontos de um aluno.

```sql
SELECT cpf, tentativa1 + tentativa2 AS soma_notas
FROM notas;
-- Soma as notas das duas tentativas de cada linha.
```

> Onde falta uma das notas (`NULL`), a soma também fica `NULL`: número + vazio = vazio.

---

### 3) Operadores booleanos (AND, OR, NOT)

Permite combinar condições.

```sql
SELECT * FROM pessoas
WHERE dt_nast < '2000-01-01' AND nome LIKE 'A%';
-- Filtra quem nasceu antes de 2000 e cujo nome começa com A.
```

---

### 4) Concatenação de strings

Útil para criar campos customizados ou mensagens.

```sql
SELECT nome || ' nasceu em ' || dt_nast AS descricao
FROM pessoas;
-- Cria frase juntando nome e data de nascimento.
```

> Quem está sem data de nascimento aparece com a frase vazia: texto + `NULL` = `NULL`.

---

### 5) Aritmética em WHERE

Permite aplicar filtros com expressões.

```sql
SELECT * FROM notas
WHERE (tentativa1 + tentativa2) / 2.0 >= 7;
-- Traz apenas quem tem média >= 7.
```

> Por que `2.0` e não `2`? As notas são números inteiros, e inteiro dividido por
> inteiro dá inteiro: `13 / 2` é `6`, mas `13 / 2.0` é `6.5`.

---

## Exercícios (múltipla escolha)

### 1) Calcular 15% de salário

Qual consulta calcula 15% de gratificação?

A)

```sql
SELECT salario + 15 FROM salarios;
```

B)

```sql
SELECT salario * 0.15 AS bonus FROM salarios;
```

C)

```sql
SELECT salario ^ 15 FROM salarios;
```

D)

```sql
SELECT 15% FROM salarios;
```

✅ **Resposta:** B

---

### 2) Somar as notas

Como somar `tentativa1` e `tentativa2`?

A) `SELECT tentativa1 + tentativa2 FROM notas;`
B) `SELECT SUM(tentativa1, tentativa2) FROM notas;`
C) `SELECT tentativa1 || tentativa2 FROM notas;`
D) `SELECT tentativa1 & tentativa2 FROM notas;`

✅ **Resposta:** A

---

### 3) Filtro com AND

Qual consulta filtra pessoas nascidas antes de 1890 cujo nome começa com “E”?

A)

```sql
SELECT * FROM pessoas 
WHERE dt_nast < '1890-01-01' AND nome LIKE 'E%';
```

B)

```sql
SELECT * FROM pessoas 
WHERE dt_nast < '1890-01-01' OR nome LIKE 'E%';
```

C)

```sql
SELECT * FROM pessoas 
WHERE NOT dt_nast < '1890-01-01' AND nome LIKE 'E%';
```

D)

```sql
SELECT * FROM pessoas 
WHERE dt_nast < '1890-01-01' AND nome = 'E%';
```

✅ **Resposta:** A

---

### 4) Concatenação de texto

Como criar uma frase como `"Anne Frank nasceu em 1929-06-12"`?

A)

```sql
SELECT nome || ' nasceu em ' || dt_nast FROM pessoas;
```

B)

```sql
SELECT CONCAT(nome ' nasceu em ' dt_nast) FROM pessoas;
```

C)

```sql
SELECT nome + ' nasceu em ' + dt_nast FROM pessoas;
```

D)

```sql
SELECT nome & ' nasceu em ' & dt_nast FROM pessoas;
```

✅ **Resposta:** A

---

### 5) Média mínima

Quem tem média das notas >= 8?

A)

```sql
SELECT * FROM notas 
WHERE (tentativa1 + tentativa2) / 2.0 >= 8;
```

B)

```sql
SELECT * FROM notas 
WHERE tentativa1 >= 8 AND tentativa2 >= 8;
```

C)

```sql
SELECT * FROM notas 
HAVING (tentativa1 + tentativa2) / 2.0 >= 8;
```

D)

```sql
SELECT * FROM notas 
WHERE tentativa1 + tentativa2 >= 8;
```

✅ **Resposta:** A

---

## Dicas rápidas

* **Aritmética**: +, -, \*, /, %, etc. podem ser usados direto em SELECT e WHERE.
* **Booleanos**: `AND`, `OR`, `NOT` ajudam a combinar filtros.
* **Concatenação**: `||` une strings. Em outras bases, você pode usar `CONCAT()`.
* **Expressões em filtros** são poderosas — podem fazer verificações de média, porcentagem e derivadas diretas no SELECT.

---

## ✔️ Confira a aula 4

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=4 n=junior
```

```text
Aula 4, Júnior  aulas/junior/aula-04.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ notas: 22 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=4 n=junior
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=4 n=junior
make status
```
