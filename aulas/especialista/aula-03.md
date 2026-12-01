# Aula 3 – SQL Especialista (Operadores de Conjunto Avançados)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios` e `cadastro_rh` (criada nesta aula)

👉 Foco do Especialista:

* **Múltiplas operações de conjunto na mesma query** (com parênteses para controlar precedência)
* **Comparação de conjuntos em várias colunas**
* **UNION/INTERSECT/EXCEPT dentro de CTEs mais elaboradas**
* **Uso de conjuntos para validar integridade/consistência de dados**
* **Exemplo prático de auditoria ou reconciliação de dados**

---

## 🔧 Comandos mostrados (comentados)

### Antes de começar: a tabela desta aula

Uma segunda lista de pessoas, como se viesse de outro sistema, com algumas divergências:

```sql
DROP TABLE IF EXISTS cadastro_rh;

CREATE TABLE cadastro_rh (
    cpf BIGINT,
    nome VARCHAR(100),
    salario NUMERIC(10,2)
);

INSERT INTO cadastro_rh (cpf, nome, salario)
VALUES
    (12345678900, 'Administrador', 1001.15),
    (32345678931, 'Anne Frank', 800.23),
    (22345678922, 'Edgar A. Poe', 1009.06),  -- nome diferente
    (3234567893, 'Edward VII', 950.00),      -- salário diferente
    (55345678955, 'Clarice Nova', NULL);     -- só existe aqui, sem salário
```

> A tabela `cadastro_rh` **não vem com o banco**: ela é criada aqui, para você praticar
> sem mexer nas tabelas do curso. O `DROP TABLE` apaga a que você criou antes, então dá
> para refazer este roteiro quantas vezes quiser. Na primeira vez o `psql` avisa
> `table "cadastro_rh" does not exist, skipping`: é normal.

---

### 1) Combinação com parênteses
Controlar ordem de avaliação explicitamente.

```sql
(SELECT cpf FROM pessoas
 INTERSECT
 SELECT cpf FROM cadastro_rh)
UNION
(SELECT cpf FROM salarios);
-- Primeiro pega os cpfs comuns entre pessoas e cadastro_rh,
-- depois une com todos de salarios.
````

---

### 2) Comparação em múltiplas colunas

```sql
SELECT cpf, nome FROM pessoas
EXCEPT
SELECT cpf, nome FROM cadastro_rh;
-- Descobre divergências completas (cpf+nome): quem falta em cadastro_rh
-- ou está lá com outro nome (procure Edgar Allan Poe).
```

---

### 3) CTEs múltiplas

```sql
WITH ativos AS (
  SELECT cpf FROM pessoas
  UNION
  SELECT cpf FROM cadastro_rh
),
sem_salario AS (
  SELECT cpf FROM ativos
  EXCEPT
  SELECT cpf FROM salarios
),
com_salario AS (
  SELECT cpf FROM ativos
  INTERSECT
  SELECT cpf FROM salarios
)
SELECT * FROM sem_salario
UNION ALL
SELECT * FROM com_salario;
-- Divide em blocos e depois recompõe com operadores de conjunto.
```

---

### 4) Auditoria prática

```sql
SELECT cpf, salario
FROM salarios
EXCEPT
SELECT cpf, salario
FROM cadastro_rh;
-- Verifica inconsistências de cadastro entre salarios e cadastro_rh.
```

---

### 5) Reconciliação entre tabelas

```sql
(SELECT 'Somente Pessoas' AS origem, cpf FROM pessoas
 EXCEPT
 SELECT 'Somente Pessoas' AS origem, cpf FROM cadastro_rh)
UNION ALL
(SELECT 'Somente Cadastro RH' AS origem, cpf FROM cadastro_rh
 EXCEPT
 SELECT 'Somente Cadastro RH' AS origem, cpf FROM pessoas);
-- Mostra quem está só em uma das tabelas.
```

---

## ⚫ Exercícios (múltipla escolha)

### 1) Precedência e parênteses

O que acontece nesta query?

```sql
SELECT cpf FROM pessoas
UNION
SELECT cpf FROM cadastro_rh
INTERSECT
SELECT cpf FROM salarios;
```

A) Executa UNION primeiro.
B) Executa INTERSECT primeiro.
C) PostgreSQL não permite.
D) Ordem depende do otimizador.

✅ **Resposta:** B

---

### 2) Diferença em múltiplas colunas

Qual consulta retorna quem está em `pessoas` mas não em `cadastro_rh`, considerando cpf e nome?

A)

```sql
SELECT cpf FROM pessoas
EXCEPT
SELECT cpf FROM cadastro_rh;
```

B)

```sql
SELECT cpf, nome FROM pessoas
EXCEPT
SELECT cpf, nome FROM cadastro_rh;
```

C)

```sql
SELECT nome FROM pessoas
EXCEPT
SELECT nome FROM cadastro_rh;
```

D)

```sql
SELECT cpf, nome FROM pessoas
INTERSECT
SELECT cpf, nome FROM cadastro_rh;
```

✅ **Resposta:** B

---

### 3) CTE com múltiplas operações

Os ativos são as pessoas de `pessoas` mais as de `cadastro_rh`. Qual consulta retorna os CPFs de ativos que não estão em `salarios`?

A)

```sql
WITH ativos AS (
  SELECT cpf FROM pessoas
  UNION
  SELECT cpf FROM cadastro_rh
),
sem_salario AS (
  SELECT cpf FROM ativos
  EXCEPT
  SELECT cpf FROM salarios
)
SELECT * FROM sem_salario;
```

B)

```sql
SELECT cpf FROM pessoas
UNION
(SELECT cpf FROM cadastro_rh
 EXCEPT
 SELECT cpf FROM salarios);
```

C)

```sql
SELECT cpf FROM pessoas
EXCEPT
SELECT cpf FROM salarios;
```

D)

```sql
SELECT cpf FROM cadastro_rh
EXCEPT
SELECT cpf FROM salarios;
```

✅ **Resposta:** A

---

### 4) Auditoria prática

Queremos saber quais pares de cpf e salário de `salarios` não estão na tabela `cadastro_rh`. Qual consulta é correta?

A)

```sql
SELECT cpf, salario FROM salarios
EXCEPT
SELECT cpf, salario FROM cadastro_rh;
```

B)

```sql
SELECT cpf, salario FROM cadastro_rh
EXCEPT
SELECT cpf, salario FROM salarios;
```

C)

```sql
SELECT cpf FROM salarios
INTERSECT
SELECT cpf FROM cadastro_rh;
```

D)

```sql
SELECT salario FROM salarios
WHERE salario NOT IN (SELECT salario FROM cadastro_rh);
```

✅ **Resposta:** A

> *Nota:* D volta vazia: com um `NULL` na lista (o salário de Clarice), o `NOT IN` nunca
> é verdadeiro. O `EXCEPT` não tem esse problema.

---

### 5) Reconciliação de dados

Qual consulta retorna quem está **apenas em uma das tabelas** (`pessoas` ou `cadastro_rh`)?

A)

```sql
(SELECT cpf FROM pessoas
 EXCEPT
 SELECT cpf FROM cadastro_rh)
UNION
(SELECT cpf FROM cadastro_rh
 EXCEPT
 SELECT cpf FROM pessoas);
```

B)

```sql
SELECT cpf FROM pessoas
INTERSECT
SELECT cpf FROM cadastro_rh;
```

C)

```sql
SELECT cpf FROM pessoas
UNION
SELECT cpf FROM cadastro_rh;
```

D)

```sql
SELECT DISTINCT cpf FROM pessoas, cadastro_rh;
```

✅ **Resposta:** A

> *Nota:* os parênteses são obrigatórios. `UNION` e `EXCEPT` têm a mesma precedência e
> rodam da esquerda para a direita: sem eles, o último `EXCEPT` apagaria do resultado
> quem está só em `pessoas`.

---

## 💡 Dicas

* Sempre use **parênteses** para deixar clara a ordem de execução.
* `EXCEPT` e `INTERSECT` podem ser usados em múltiplas colunas.
* Combine `CTEs` + operadores de conjunto para organizar consultas complexas.
* Conjuntos são ótimos para **auditoria, reconciliação e consistência de dados**.

---

## ✔️ Confira a aula 3

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=3 n=especialista
```

```text
Aula 3, Especialista  aulas/especialista/aula-03.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ cadastro_rh tem as 5 pessoas
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=3 n=especialista
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=3 n=especialista
make status
```
