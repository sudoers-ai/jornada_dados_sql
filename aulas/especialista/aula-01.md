# Aula 1 – SQL Especialista (CTEs Recursivas, Janela e Regex)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`

👉 Foco do especialista:

* **Subqueries correlacionadas** (dependem da linha externa)
* **CTEs recursivas**
* **Window functions** (`ROW_NUMBER`, `LAG`)
* **Expressões regulares (`~`)**
* **Funções de datas (`AGE`)**

---

## 🔧 Comandos mostrados (comentados)

### 1) Subquery correlacionada
Comparar cada salário com a média do seu próprio departamento.

```sql
SELECT s.cpf, s.depart, s.salario
FROM salarios s
WHERE s.salario > (SELECT AVG(s2.salario) FROM salarios s2
                   WHERE s2.depart = s.depart);
-- Só retorna salários acima da média do departamento.
-- É correlacionada porque a subquery usa s.depart, da linha externa.
````

---

### 2) Window function – ranking

Numerar pessoas pela data de nascimento.

```sql
SELECT nome, dt_nast,
       ROW_NUMBER() OVER (ORDER BY dt_nast) AS posicao
FROM pessoas;
-- Cria ranking de idade, do mais velho (data mais antiga) ao mais novo.
-- Quem está sem data (NULL) fica nas últimas posições.
```

---

### 3) Window function – diferenças

Comparar cada salário com o anterior.

```sql
SELECT cpf, salario,
       LAG(salario) OVER (ORDER BY salario) AS salario_anterior,
       salario - LAG(salario) OVER (ORDER BY salario) AS diferenca
FROM salarios;
-- Mostra diferença de cada salário para o anterior.
-- O menor salário não tem anterior: fica NULL.
```

---

### 4) CTE recursiva

Gerar números de 1 a 10 (útil para simulações ou joins).

```sql
WITH RECURSIVE numeros AS (
  SELECT 1 AS n
  UNION ALL
  SELECT n+1 FROM numeros WHERE n < 10
)
SELECT * FROM numeros;
-- Constrói uma sequência recursiva.
```

---

### 5) Regex em WHERE

Encontrar nomes que começam com “A” e terminam com “r”.

```sql
SELECT * FROM pessoas
WHERE nome ~ '^A.*r$';
-- Usa regex: ^ = início, .* = qualquer coisa, $ = final.
```

---

### 6) Datas – diferença em anos

Calcular idade a partir de uma data de nascimento.

```sql
SELECT nome, AGE(dt_nast) AS idade
FROM pessoas;
-- AGE retorna intervalo entre data de nascimento e hoje.
```

---

## ⚫ Exercícios (múltipla escolha)

### 1) Salários acima da média

Qual consulta retorna apenas salários maiores que a média geral?

A)

```sql
SELECT salario FROM salarios 
WHERE salario > (SELECT AVG(salario) FROM salarios);
```

B)

```sql
SELECT salario FROM salarios 
WHERE AVG(salario) > salario;
```

C)

```sql
SELECT salario FROM salarios 
HAVING salario > AVG(salario);
```

D)

```sql
SELECT salario FROM salarios WHERE salario IN AVG;
```

✅ **Resposta:** A

---

### 2) Ranking por idade

Qual comando gera um ranking do mais velho para o mais novo?

A)

```sql
SELECT nome, dt_nast,
       ROW_NUMBER() OVER (ORDER BY dt_nast) AS posicao
FROM pessoas;
```

B)

```sql
SELECT nome, dt_nast, RANK(dt_nast) FROM pessoas;
```

C)

```sql
SELECT nome, dt_nast, POSITION(dt_nast) OVER() FROM pessoas;
```

D)

```sql
SELECT nome, dt_nast, COUNT(*) OVER(dt_nast) FROM pessoas;
```

✅ **Resposta:** A

---

### 3) Diferença entre salários

Como calcular a diferença de cada salário para o anterior?

A)

```sql
SELECT cpf, salario,
       salario - LAG(salario) OVER (ORDER BY salario) AS diff
FROM salarios;
```

B)

```sql
SELECT cpf, salario,
       salario - PREV(salario) OVER (ORDER BY salario) AS diff
FROM salarios;
```

C)

```sql
SELECT cpf, salario,
       DIFF(salario) OVER (ORDER BY salario) AS diff
FROM salarios;
```

D)

```sql
SELECT cpf, salario,
       LAG(salario) - salario OVER (ORDER BY salario) AS diff
FROM salarios;
```

✅ **Resposta:** A

---

### 4) Gerar sequência 1 a 10

Qual CTE recursiva está correta?

A)

```sql
WITH RECURSIVE numeros AS (
  SELECT 1 AS n
  UNION ALL
  SELECT n+1 FROM numeros WHERE n < 10
)
SELECT * FROM numeros;
```

B)

```sql
WITH numeros AS (
  SELECT generate_series(1,10)
)
SELECT * FROM numeros;
```

C)

```sql
CREATE TEMP TABLE numeros AS 
SELECT 1 TO 10;
```

D)

```sql
WITH RECURSIVE n AS (SELECT 1 TO 10) SELECT * FROM n;
```

✅ **Resposta:** A

> *Nota:* B também funciona, mas usa `generate_series`, não uma CTE recursiva.

---

### 5) Regex em nomes

Como buscar nomes que começam com “A” e terminam com “r”?

A) `SELECT * FROM pessoas WHERE nome ~ '^A.*r$';`
B) `SELECT * FROM pessoas WHERE nome LIKE '^A.*r$';`
C) `SELECT * FROM pessoas WHERE nome REGEX '^A.*r$';`
D) `SELECT * FROM pessoas WHERE nome MATCHES '^A.*r$';`

✅ **Resposta:** A

---

### 6) Calcular idade

Qual consulta usa a função `AGE` corretamente?

A)

```sql
SELECT nome, AGE(dt_nast) AS idade
FROM pessoas;
```

B)

```sql
SELECT nome, DATE_PART('age', dt_nast) FROM pessoas;
```

C)

```sql
SELECT nome, DATEDIFF(NOW(), dt_nast) FROM pessoas;
```

D)

```sql
SELECT nome, idade() FROM pessoas;
```

✅ **Resposta:** A

---

## 💡 Dicas finais

* **Subqueries correlacionadas** são muito poderosas, mas podem ser lentas em tabelas grandes.
* **Window functions** abrem caminho para análises avançadas sem precisar de `GROUP BY`.
* **CTEs recursivas** resolvem problemas de hierarquia, árvores e sequências.
* **Regex** deixa os filtros textuais extremamente flexíveis.
* Funções de data (`AGE`, `DATE_TRUNC`, `EXTRACT`) são essenciais em cenários reais.

---

## ✔️ Confira a aula 1

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=1 n=especialista
```

```text
Aula 1, Especialista  aulas/especialista/aula-01.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=1 n=especialista
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=1 n=especialista
make status
```
