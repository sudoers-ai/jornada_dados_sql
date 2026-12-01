# Aula 2 – SQL Especialista (JOINs Avançados e LATERAL)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`, `notas`

👉 Recursos que **vão além dos JOINs tradicionais** e exigem entendimento mais profundo do PostgreSQL:

* **LATERAL JOIN (APPLY)** para consultas dependentes.
* **CTEs com múltiplos JOINs**.
* **ANTI JOIN (usando LEFT JOIN + IS NULL)** para identificar ausências.
* **SEMI JOIN (usando EXISTS)** para verificar existência sem duplicar.
* **JOIN com funções de tabela**.
* **Performance** com `EXPLAIN ANALYZE`.

---

## 🔧 Comandos mostrados (comentados)

### 1) LATERAL JOIN (dependente da linha anterior)
Permite usar valores da tabela da esquerda dentro da subquery da direita.

```sql
SELECT p.nome, n.media
FROM pessoas p
JOIN LATERAL (
    SELECT AVG((tentativa1 + tentativa2) / 2.0) AS media
    FROM notas n
    WHERE n.cpf = p.cpf
) n ON true;
-- Para cada pessoa, calcula a média de suas notas.
````

> Quem não tem nenhuma nota aparece com a média vazia. As linhas de `notas` em que
> falta uma das tentativas (`NULL`) ficam fora da média.

---

### 2) CTE com múltiplos JOINs

Organizar consultas complexas em blocos.

```sql
WITH base AS (
  SELECT p.cpf, p.nome, s.salario, n.tentativa1
  FROM pessoas p
  LEFT JOIN salarios s ON p.cpf = s.cpf
  LEFT JOIN notas n ON p.cpf = n.cpf
)
SELECT * FROM base WHERE salario > 1000;
-- CTE torna a query mais legível e reaproveitável.
-- Quem tem várias linhas em notas aparece várias vezes.
```

---

### 3) ANTI JOIN (quem não tem correspondência)

Encontrar pessoas sem salário.

```sql
SELECT p.nome
FROM pessoas p
LEFT JOIN salarios s ON p.cpf = s.cpf
WHERE s.cpf IS NULL;
-- Pessoas sem salário.
```

---

### 4) SEMI JOIN (existência)

Verificar quem tem notas, mas sem repetir linhas.

```sql
SELECT p.nome
FROM pessoas p
WHERE EXISTS (
  SELECT 1 FROM notas n WHERE n.cpf = p.cpf
);
-- Cada pessoa que tem notas aparece uma vez só.
-- Com JOIN, ela se repetiria para cada linha de notas.
```

---

### 5) JOIN com função de tabela

Exemplo usando `generate_series` como tabela.

```sql
SELECT p.nome, g.n
FROM pessoas p
JOIN generate_series(1,3) g(n) ON true;
-- Combina cada pessoa com os números 1 a 3.
```

---

### 6) Performance: EXPLAIN em JOIN

Verificando custo de um JOIN.

```sql
EXPLAIN ANALYZE
SELECT p.nome, s.salario
FROM pessoas p
INNER JOIN salarios s ON p.cpf = s.cpf;
-- Sempre analise planos em JOINs pesados.
```

---

## ⚫ Exercícios (múltipla escolha)

### 1) LATERAL JOIN

Qual consulta calcula corretamente a média de notas de cada pessoa?

A)

```sql
SELECT p.nome, n.media
FROM pessoas p
JOIN LATERAL (
  SELECT AVG((tentativa1 + tentativa2) / 2.0) AS media
  FROM notas n WHERE n.cpf = p.cpf
) n ON true;
```

B)

```sql
SELECT p.nome, AVG(tentativa1 + tentativa2) / 2.0
FROM pessoas p, notas n;
```

C)

```sql
SELECT p.nome, media FROM pessoas p NATURAL JOIN notas;
```

D)

```sql
SELECT p.nome, (tentativa1 + tentativa2) / 2.0 FROM pessoas p;
```

✅ **Resposta:** A

---

### 2) ANTI JOIN

Como listar apenas pessoas sem salário?

A)

```sql
SELECT p.nome FROM pessoas p
LEFT JOIN salarios s ON p.cpf = s.cpf
WHERE s.cpf IS NULL;
```

B)

```sql
SELECT p.nome FROM pessoas p
INNER JOIN salarios s ON p.cpf <> s.cpf;
```

C)

```sql
SELECT p.nome FROM pessoas p
WHERE NOT EXISTS (SELECT 1 FROM salarios);
```

D)

```sql
SELECT p.nome FROM pessoas p FULL JOIN salarios s;
```

✅ **Resposta:** A

---

### 3) SEMI JOIN

Qual consulta usa um **SEMI JOIN** para listar só as pessoas com notas (sem duplicar)?

A)

```sql
SELECT p.nome FROM pessoas p
WHERE EXISTS (SELECT 1 FROM notas n WHERE n.cpf = p.cpf);
```

B)

```sql
SELECT DISTINCT p.nome FROM pessoas p
JOIN notas n ON p.cpf = n.cpf;
```

C)

```sql
SELECT p.nome FROM pessoas p
FULL JOIN notas n ON p.cpf = n.cpf;
```

D)

```sql
SELECT p.nome FROM pessoas;
```

✅ **Resposta:** A

> *Nota:* B traz os mesmos nomes aqui, mas não é um SEMI JOIN: ela junta tudo, com as
> repetições, e só depois o `DISTINCT` as remove. É menos eficiente em tabelas grandes
> e uniria duas pessoas diferentes com o mesmo nome.

---

### 4) JOIN com função de tabela

Qual consulta combina cada pessoa com os números de 1 a 5?

A)

```sql
SELECT p.nome, g.n
FROM pessoas p
JOIN generate_series(1,5) g(n) ON true;
```

B)

```sql
SELECT p.nome, series.n
FROM pessoas p
JOIN (1 TO 5) series;
```

C)

```sql
SELECT p.nome, n FROM pessoas p CROSS JOIN (1,2,3,4,5);
```

D)

```sql
SELECT p.nome, n FROM pessoas p NATURAL JOIN generate_series(1,5);
```

✅ **Resposta:** A

---

### 5) Performance

Qual comando mostra o **plano de execução real** de um JOIN?

A) `DESCRIBE SELECT * FROM pessoas p JOIN salarios s ON p.cpf = s.cpf;`
B) `SHOW PLAN SELECT * FROM pessoas p JOIN salarios s ON p.cpf = s.cpf;`
C) `EXPLAIN ANALYZE SELECT * FROM pessoas p JOIN salarios s ON p.cpf = s.cpf;`
D) `PLAN JOIN SELECT * FROM pessoas p JOIN salarios s ON p.cpf = s.cpf;`

✅ **Resposta:** C

---

## 💡 Dicas finais

* **LATERAL JOIN** é a arma secreta para consultas linha-a-linha.
* Use **ANTI JOIN** (`LEFT JOIN ... WHERE IS NULL`) para encontrar ausentes.
* Prefira **EXISTS (SEMI JOIN)** quando só precisa saber se algo existe.
* **Funções de tabela** (`generate_series`, `unnest`) são poderosas aliadas.
* Sempre analise **EXPLAIN ANALYZE** em joins complexos para entender custo.

---

## ✔️ Confira a aula 2

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=2 n=especialista
```

```text
Aula 2, Especialista  aulas/especialista/aula-02.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ notas: 22 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=2 n=especialista
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=2 n=especialista
make status
```
