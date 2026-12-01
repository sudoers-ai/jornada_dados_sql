# Aula 1 – SQL Intermediário (Funções no SELECT, FROM e WHERE)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`, `datas`

---

## 🔧 Comandos mostrados (comentados)

### 1) CAST – converter tipos
Útil para transformar inteiros em texto, ou datas em texto/números.

```sql
SELECT cpf, CAST(salario AS text) AS salario_txt
FROM salarios;
-- Converte salário (número) para texto.
````

### 2) CASE – criar colunas condicionais

Permite lógica IF/ELSE dentro do SELECT.

```sql
SELECT nome,
       CASE 
         WHEN dt_nast IS NULL THEN 'Sem data de nascimento'
         WHEN EXTRACT(YEAR FROM AGE(dt_nast)) < 18 THEN 'Menor de idade'
         WHEN EXTRACT(YEAR FROM AGE(dt_nast)) BETWEEN 18 AND 59 THEN 'Adulto'
         ELSE 'Idoso'
       END AS classificacao
FROM pessoas;
-- Classifica cada pessoa conforme a idade.
```

> A tabela guarda a data de nascimento, não a idade. `AGE(dt_nast)` calcula o tempo
> até hoje e `EXTRACT(YEAR FROM ...)` pega só os anos. O primeiro `WHEN` cuida de quem
> está sem data: sem ele, essas pessoas cairiam no `ELSE` e virariam 'Idoso'.

### 3) DISTINCT – valores únicos

Remove duplicatas de um campo específico.

```sql
SELECT DISTINCT EXTRACT(YEAR FROM dt_nast) AS ano_nascimento
FROM pessoas;
-- Lista anos de nascimento únicos: duas pessoas nasceram em 2000, mas ele aparece uma vez.
-- As pessoas sem data viram uma única linha vazia (NULL).
```

### 4) Funções no WHERE – CAST + filtros

Converter para comparar corretamente.

```sql
SELECT * 
FROM datas
WHERE CAST(datahorario AS date) = '2016-05-28';
-- 'datahorario' tem data e hora; o CAST deixa só a data para comparar.
-- Sem ele, a comparação seria com a meia-noite do dia 28 e não traria nada.
```

### 5) Funções no FROM – subconsulta como tabela

Podemos criar uma tabela derivada.

```sql
SELECT nome, dt_nast
FROM (
  SELECT * FROM pessoas WHERE dt_nast >= '2000-01-01'
) AS jovens;
-- Subconsulta vira tabela 'jovens'.
```

---

## 🟡 Exercícios (múltipla escolha)

### 1) Converter salário para texto

Qual comando transforma a coluna `salario` em texto?

A) `SELECT salario::text FROM salarios;`
B) `SELECT CAST(salario AS text) FROM salarios;`
C) `SELECT TO_TEXT(salario) FROM salarios;`
D) Ambas A e B estão corretas.

✅ **Resposta:** D

---

### 2) Classificação por idade

Queremos classificar pessoas como "Jovem" (nascidas de 2000 em diante) e "Adulto" (as demais). Qual consulta está correta?

A)

```sql
SELECT nome,
       CASE WHEN dt_nast >= '2000-01-01' THEN 'Jovem' ELSE 'Adulto' END AS faixa
FROM pessoas;
```

B)

```sql
SELECT nome,
       IF dt_nast >= '2000-01-01' THEN 'Jovem' ELSE 'Adulto'
FROM pessoas;
```

C)

```sql
SELECT nome,
       SWITCH(dt_nast >= '2000-01-01','Jovem','Adulto')
FROM pessoas;
```

D)

```sql
SELECT nome, dt_nast < '2000-01-01' ? 'Adulto' : 'Jovem'
FROM pessoas;
```

✅ **Resposta:** A

> *Nota:* quem está sem data de nascimento cai no `ELSE` e vira 'Adulto'. Para separar,
> use antes um `WHEN dt_nast IS NULL`, como no exemplo 2.

---

### 3) Datas de nascimento distintas

Qual comando traz somente datas de nascimento únicas?

A) `SELECT DISTINCT dt_nast FROM pessoas;`
B) `SELECT dt_nast FROM pessoas ORDER BY dt_nast;`
C) `SELECT dt_nast UNIQUE FROM pessoas;`
D) `SELECT dt_nast FROM pessoas WHERE DISTINCT;`

✅ **Resposta:** A

---

### 4) Filtrar pela data

Sabendo que a coluna `datahorario` guarda data **e hora**, como trazer os registros do dia 28/05/2016, em qualquer horário?

A)

```sql
SELECT * FROM datas WHERE datahorario = '2016-05-28';
```

B)

```sql
SELECT * FROM datas WHERE CAST(datahorario AS date) = '2016-05-28';
```

C)

```sql
SELECT * FROM datas WHERE TO_DATE(datahorario) = '2016-05-28';
```

D)

```sql
SELECT * FROM datas WHERE datahorario IN (2016);
```

✅ **Resposta:** B

---

### 5) Subconsulta no FROM

Qual consulta está correta para listar pessoas nascidas de 2000 em diante a partir de uma tabela derivada?

A)

```sql
SELECT nome, dt_nast
FROM (SELECT * FROM pessoas WHERE dt_nast >= '2000-01-01') AS jovens;
```

B)

```sql
SELECT nome, dt_nast
FROM pessoas WHERE dt_nast >= '2000-01-01';
```

C)

```sql
SELECT nome, dt_nast
FROM (pessoas WHERE dt_nast >= '2000-01-01');
```

D)

```sql
SELECT nome, dt_nast
FROM jovens;
```

✅ **Resposta:** A

> *Nota:* B também traria o mesmo resultado, mas o exercício pede uso de **FROM com subconsulta**.

---

## 💡 Dicas finais

* Use `CAST` quando o tipo da coluna não bate com o tipo do filtro.
* `CASE` é poderoso para criar colunas calculadas e rótulos dinâmicos.
* Prefira `DISTINCT` a `GROUP BY` quando só precisa eliminar duplicatas.
* Subconsultas no `FROM` são chamadas **tabelas derivadas** e podem simplificar consultas mais complexas.

---

## ✔️ Confira a aula 1

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=1 n=pleno
```

```text
Aula 1, Pleno  aulas/pleno/aula-01.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ datas: 3 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=1 n=pleno
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=1 n=pleno
make status
```
