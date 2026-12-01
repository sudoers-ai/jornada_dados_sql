Nesta aula:

* Funções matemáticas (`ROUND`, `CEIL`, `FLOOR`, `POWER`)
* Operadores booleanos combinados (`AND`, `OR`, `NOT`) em condições mais complexas
* Operadores de comparação (`BETWEEN`, `IN`)
* Concatenação + `CASE` para personalizar resultados
* Uso prático em filtros e projeções

---

# Aula 4 – SQL Intermediário (Operadores na Prática)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`

---

## 🔧 Comandos mostrados (comentados)

### 1) Arredondamento
```sql
SELECT cpf, ROUND(salario, 1) AS salario_arredondado
FROM salarios;
-- Arredonda salário para 1 casa decimal (na tabela, ele tem 2).
````

---

### 2) Funções matemáticas

```sql
SELECT cpf,
       CEIL(salario)   AS teto,
       FLOOR(salario)  AS piso,
       POWER(salario,2) AS ao_quadrado
FROM salarios;
-- CEIL = arredonda pra cima
-- FLOOR = arredonda pra baixo
-- POWER = potência
```

---

### 3) Operadores de comparação

```sql
SELECT * FROM pessoas
WHERE dt_nast BETWEEN '1980-01-01' AND '2000-12-31';
-- Traz pessoas nascidas de 1980 a 2000.
```

```sql
SELECT * FROM pessoas
WHERE nome IN ('Anne Frank','Edward VII','Sidney');
-- Filtro com múltiplos valores.
```

---

### 4) Expressões booleanas complexas

```sql
SELECT * FROM pessoas
WHERE (dt_nast > '1980-01-01' AND dt_nast < '2001-01-01')
  OR nome LIKE 'E%';
-- Combinações com parênteses.
```

---

### 5) Concatenação com CASE

```sql
SELECT nome || ' tem idade de ' || EXTRACT(YEAR FROM AGE(dt_nast)) || ' anos, categoria: ' ||
       CASE
         WHEN EXTRACT(YEAR FROM AGE(dt_nast)) < 18 THEN 'Menor'
         WHEN EXTRACT(YEAR FROM AGE(dt_nast)) BETWEEN 18 AND 59 THEN 'Adulto'
         ELSE 'Sênior'
       END AS descricao
FROM pessoas;
-- Usa operadores e CASE para enriquecer a saída.
```

> `AGE(dt_nast)` calcula o tempo da data de nascimento até hoje, e `EXTRACT(YEAR FROM ...)`
> pega os anos. Quem está sem data aparece com a frase vazia: texto + `NULL` = `NULL`.

---

## 🟡 Exercícios (múltipla escolha)

### 1) Arredondar salário

Como arredondar salários para duas casas decimais?

A) `SELECT ROUND(salario,2) FROM salarios;`
B) `SELECT salario,2 FROM salarios;`
C) `SELECT ROUND(2,salario) FROM salarios;`
D) `SELECT CEIL(salario,2) FROM salarios;`

✅ **Resposta:** A

---

### 2) Potência

Como calcular o quadrado do salário?

A) `SELECT POWER(salario,2) FROM salarios;`
B) `SELECT salario * 2 FROM salarios;`
C) `SELECT EXP(salario,2) FROM salarios;`
D) `SELECT salario**2 FROM salarios;`

✅ **Resposta:** A
(*Obs:* em PostgreSQL, `salario ^ 2` também funciona, mas o padrão SQL é `POWER`. O operador `**` não existe.)

---

### 3) Intervalo de datas

Qual consulta lista pessoas nascidas de 1980 a 2000?

A)

```sql
SELECT * FROM pessoas WHERE dt_nast = '1980-01-01' AND dt_nast = '2000-12-31';
```

B)

```sql
SELECT * FROM pessoas WHERE dt_nast BETWEEN '1980-01-01' AND '2000-12-31';
```

C)

```sql
SELECT * FROM pessoas WHERE dt_nast > '1980-01-01' OR dt_nast < '2000-12-31';
```

D)

```sql
SELECT * FROM pessoas WHERE dt_nast IN ('1980-01-01','2000-12-31');
```

✅ **Resposta:** B

---

### 4) Condição booleana

Qual consulta traz pessoas nascidas depois de 1990 **ou** cujo nome começa com "E"?

A)

```sql
SELECT * FROM pessoas 
WHERE dt_nast > '1990-12-31' OR nome LIKE 'E%';
```

B)

```sql
SELECT * FROM pessoas 
WHERE dt_nast > '1990-12-31' AND nome LIKE 'E%';
```

C)

```sql
SELECT * FROM pessoas 
WHERE NOT dt_nast > '1990-12-31';
```

D)

```sql
SELECT * FROM pessoas 
WHERE dt_nast > '1990-12-31' AND NOT nome LIKE 'E%';
```

✅ **Resposta:** A

---

### 5) Concatenação com CASE

Qual consulta gera frases no formato `"<nome> tem idade de <idade> anos, categoria: <categoria>"`?

A)

```sql
SELECT nome || ' tem idade de ' || EXTRACT(YEAR FROM AGE(dt_nast)) || ' anos, categoria: ' ||
CASE WHEN EXTRACT(YEAR FROM AGE(dt_nast)) < 18 THEN 'Menor'
     WHEN EXTRACT(YEAR FROM AGE(dt_nast)) BETWEEN 18 AND 59 THEN 'Adulto'
     ELSE 'Sênior'
END
FROM pessoas;
```

B)

```sql
SELECT CONCAT(nome, dt_nast, categoria) FROM pessoas;
```

C)

```sql
SELECT nome + dt_nast + ' anos' FROM pessoas;
```

D)

```sql
SELECT nome & dt_nast & ' anos' FROM pessoas;
```

✅ **Resposta:** A

---

## 💡 Dicas

* Operadores aritméticos podem ser combinados com funções matemáticas.
* Sempre use **parênteses** para deixar claro o que deve ser avaliado primeiro em condições booleanas.
* `BETWEEN` e `IN` são atalhos úteis para simplificar expressões complexas.
* A concatenação (`||`) junto com `CASE` é poderosa para criar relatórios textuais.

---

## ✔️ Confira a aula 4

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=4 n=pleno
```

```text
Aula 4, Pleno  aulas/pleno/aula-04.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=4 n=pleno
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=4 n=pleno
make status
```
