Aqui não é só “como usar JOINs”, mas **como pensar em performance, tuning e arquitetura de consultas**: como o PostgreSQL decide o plano, quando trocar estratégia, e como proteger a base contra consultas ruins.

👉 Foco Nível Sudoers em JOINs:

* **EXPLAIN ANALYZE e planos de join (Nested Loop, Hash Join, Merge Join)**
* **Índices que ajudam ou atrapalham em joins**
* **Particionamento lógico (estratégia para tabelas grandes)**
* **Reescrevendo consultas para performance**
* **Hints práticos e boas práticas**
* **Armadilhas de FULL JOIN e CROSS JOIN em produção**

---

# Aula 2 – Nível Sudoers 🛡️ (Joins e Performance)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`

---

## 🔧 Comandos mostrados (comentados)

### 1) EXPLAIN ANALYZE – ver plano real
Identificar estratégia de join usada pelo PostgreSQL.

```sql
EXPLAIN ANALYZE
SELECT p.nome, s.salario
FROM pessoas p
INNER JOIN salarios s ON p.cpf = s.cpf;
-- Mostra se o PostgreSQL usou Nested Loop, Hash Join ou Merge Join.
````

---

### 2) Nested Loop vs Hash Join

Forçar um tipo de join com parâmetro de sessão (só para estudo).

```sql
SET enable_hashjoin = off;
EXPLAIN ANALYZE
SELECT p.nome, s.salario
FROM pessoas p
JOIN salarios s ON p.cpf = s.cpf;
-- Sem o Hash Join, sobram o Nested Loop e o Merge Join.

RESET enable_hashjoin;
-- Volta ao padrão: não deixe a sessão com o Hash Join desligado.
```

---

### 3) Índice para acelerar JOIN

Garantir índice na chave de junção.

```sql
CREATE INDEX IF NOT EXISTS idx_pessoas_cpf ON pessoas(cpf);
-- Sem índice, o JOIN pode virar um scan custoso.
```

> `salarios.cpf` já tem índice, porque é chave primária; `pessoas.cpf` não tinha. Com
> tabelas pequenas como estas, o PostgreSQL pode preferir ler tudo (`Seq Scan`) mesmo
> com o índice.

---

### 4) Reescrevendo consulta para performance

Evitar FULL JOIN quando basta LEFT + filtro.

```sql
-- Ruim (pesado)
SELECT p.nome, s.salario
FROM pessoas p
FULL JOIN salarios s ON p.cpf = s.cpf;

-- Melhor
SELECT p.nome, s.salario
FROM pessoas p
LEFT JOIN salarios s ON p.cpf = s.cpf;
```

---

### 5) Particionamento lógico

Exemplo de junção com tabela particionada.

```sql
DROP TABLE IF EXISTS salarios_historico;

CREATE TABLE salarios_historico (
    cpf BIGINT,
    salario NUMERIC(10,2),
    mes DATE
) PARTITION BY RANGE (mes);

CREATE TABLE salarios_2024 PARTITION OF salarios_historico
FOR VALUES FROM ('2024-01-01') TO ('2025-01-01');

CREATE TABLE salarios_2025 PARTITION OF salarios_historico
FOR VALUES FROM ('2025-01-01') TO ('2026-01-01');

INSERT INTO salarios_historico (cpf, salario, mes)
SELECT cpf, salario, DATE '2024-05-01' FROM salarios
UNION ALL
SELECT cpf, salario, DATE '2025-05-01' FROM salarios;
```

> A tabela `salarios_historico` **não vem com o banco**: ela é criada aqui, para você praticar
> sem mexer nas tabelas do curso. O `DROP TABLE` apaga a de uma vez anterior, então
> dá para refazer este roteiro quantas vezes quiser. Na primeira vez o `psql` avisa
> `table "salarios_historico" does not exist, skipping`: é normal.

```sql
EXPLAIN
SELECT p.nome, h.salario
FROM pessoas p
JOIN salarios_historico h ON h.cpf = p.cpf
WHERE h.mes >= '2024-01-01' AND h.mes < '2025-01-01';
-- Só a partição salarios_2024 aparece no plano.
-- Consultas em joins podem ficar mais rápidas se o PostgreSQL ignorar partições irrelevantes.
```

---

### 6) CROSS JOIN em produção (armadilha)

Cuidado com o produto cartesiano.

```sql
SELECT COUNT(*)
FROM pessoas p
CROSS JOIN salarios s;
-- Aqui são 11 × 9 = 99 linhas. Se p=1.000 e s=10.000 → resultado = 10 milhões de linhas.
```

---

## 🟣 Exercícios (múltipla escolha)

### 1) Plano de execução

Qual comando mostra o plano de execução **real** de uma query?

A) `EXPLAIN SELECT * FROM pessoas;`
B) `EXPLAIN ANALYZE SELECT * FROM pessoas;`
C) `DESCRIBE SELECT * FROM pessoas;`
D) `SHOW PLAN SELECT * FROM pessoas;`

✅ **Resposta:** B

---

### 2) Estratégias de JOIN

Quais são os tipos principais de join executados internamente pelo PostgreSQL?

A) Nested Loop, Hash Join, Merge Join
B) INNER, LEFT, RIGHT, FULL
C) Index Join, Bitmap Join, Parallel Join
D) Loop Join, Cross Join, Self Join

✅ **Resposta:** A

---

### 3) Índices em joins

Por que criar índice em colunas usadas no JOIN?

A) Para reduzir custo de busca e evitar full table scan.
B) Para alterar o resultado da query.
C) Para obrigar o uso de CROSS JOIN.
D) Para eliminar a necessidade do ON.

✅ **Resposta:** A

---

### 4) FULL JOIN vs LEFT JOIN

Quando evitar FULL JOIN?

A) Quando queremos todos os registros de ambas as tabelas.
B) Quando basta garantir todos da tabela principal (usando LEFT JOIN).
C) Quando não existem colunas em comum.
D) Nunca, FULL JOIN é sempre a melhor opção.

✅ **Resposta:** B

---

### 5) CROSS JOIN em produção

Se `pessoas` tem 500 registros e `salarios` tem 2.000, quantas linhas gera um CROSS JOIN?

A) 2.000
B) 500
C) 1.000.000
D) 10.000

✅ **Resposta:** C (500 × 2000 = 1.000.000)

---

### 6) Particionamento lógico

Qual a vantagem de particionar uma tabela usada em JOINs?

A) Reduz o tamanho da query escrita.
B) Permite ao PostgreSQL ignorar partições irrelevantes e melhorar a performance.
C) Altera o resultado final da consulta.
D) Substitui a necessidade de índices.

✅ **Resposta:** B

---

## 🛡️ Dicas finais de Guardião

* Sempre rode **EXPLAIN ANALYZE** antes de confiar em um JOIN em tabelas grandes.
* Teste estratégias (Nested Loop, Hash Join, Merge Join) e veja a diferença no custo.
* **FULL JOIN** quase sempre pode ser substituído por LEFT/RIGHT.
* **CROSS JOIN** deve ser evitado, exceto em casos de combinação intencional.
* Índices bem colocados mudam a vida em JOINs complexos.
* Pense como Guardião: não basta “funcionar”, tem que ser **eficiente e seguro**.

---

## ✔️ Confira a aula 2

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=2 n=sudoers
```

```text
Aula 2, Sudoers  aulas/sudoers/aula-02.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ o índice em pessoas(cpf) existe
✅ salarios_historico tem 9 linhas em cada partição
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=2 n=sudoers
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=2 n=sudoers
make status
```
