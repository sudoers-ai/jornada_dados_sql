Aqui não é só “saber usar UNION/INTERSECT/EXCEPT”, mas **pensar como arquiteto**: otimização, armadilhas, uso avançado em cenários reais e tuning de consultas com operadores de conjuntos.

👉 Foco do nível Sudoers:

* **EXPLAIN ANALYZE em UNION/INTERSECT/EXCEPT**
* Diferença prática entre `UNION` vs `UNION ALL` em tabelas grandes (custo de deduplicação)
* **Set operations com múltiplas colunas**
* **Uso combinado com CTEs e índices**
* **Estratégias de tuning e pitfalls** (duplicatas, ordenação global, memória)
* Quando **reescrever com JOIN/EXISTS** em vez de operadores de conjuntos

---

# Aula 3 – Nível Sudoers 🛡️ (Teoria dos Conjuntos e Performance)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`, `pessoas_filial`, `salarios_filial`

---

## 🔧 Comandos mostrados (comentados)

Para comparar conjuntos é preciso ter com quem comparar. Crie os dados de uma filial:

```sql
DROP TABLE IF EXISTS pessoas_filial, salarios_filial;

CREATE TABLE pessoas_filial (
    cpf BIGINT,
    nome VARCHAR(100),
    dt_nast DATE
);

INSERT INTO pessoas_filial (cpf, nome, dt_nast)
VALUES
    (32345678931, 'Anne Frank', '1929-06-12'),
    (22345678922, 'Edgar Allan Poe', '1849-10-07'),
    (3234567893, 'Edward VII', '1894-06-23'),
    (55345678955, 'Ada Lovelace', '1815-12-10');

CREATE TABLE salarios_filial AS
SELECT cpf, salario FROM salarios;

UPDATE salarios_filial SET salario = 950.00 WHERE cpf = 340008999;
```

> As tabelas `pessoas_filial` e `salarios_filial` **não vêm com o banco**: elas são criadas aqui, para você
> praticar sem mexer nas tabelas do curso. O `DROP TABLE` apaga as de uma vez anterior,
> então dá para refazer este roteiro quantas vezes quiser. Na primeira vez o `psql`
> avisa `table "pessoas_filial" does not exist, skipping`: é normal.

### 1) Plano de execução em UNION
```sql
EXPLAIN ANALYZE
SELECT cpf FROM pessoas
UNION
SELECT cpf FROM pessoas_filial;
-- Mostra que o PostgreSQL executa cada SELECT separadamente,
-- depois aplica deduplicação global (custo extra).
````

---

### 2) UNION ALL em bases grandes

```sql
SELECT cpf FROM pessoas
UNION ALL
SELECT cpf FROM pessoas_filial;
-- Muito mais rápido, pois não faz deduplicação.
-- Em bases grandes, pode reduzir custo de minutos para segundos.
```

---

### 3) INTERSECT em múltiplas colunas

```sql
SELECT nome, dt_nast FROM pessoas
INTERSECT
SELECT nome, dt_nast FROM pessoas_filial;
-- Comparação feita em pares de colunas.
-- Só retorna se *todas* as colunas baterem: Edward VII fica de fora, porque a data
-- dele é diferente na filial.
```

---

### 4) EXCEPT para auditoria de múltiplas colunas

```sql
SELECT cpf, salario FROM salarios
EXCEPT
SELECT cpf, salario FROM salarios_filial;
-- Descobre divergências completas (cpf + salário).
```

---

### 5) CTE com tuning

```sql
WITH ativos AS (
  SELECT cpf FROM pessoas
  UNION ALL
  SELECT cpf FROM pessoas_filial
)
SELECT * FROM ativos a
WHERE NOT EXISTS (
  SELECT 1 FROM salarios s WHERE s.cpf = a.cpf
);
-- Mistura UNION ALL (rápido) + EXISTS (eficiente para verificar ausência).
```

---

### 6) Reescrevendo para performance

```sql
-- Versão com EXCEPT
SELECT cpf FROM pessoas
EXCEPT
SELECT cpf FROM salarios;

-- Versão reescrita (geralmente mais rápida em bases grandes)
SELECT p.cpf
FROM pessoas p
WHERE NOT EXISTS (SELECT 1 FROM salarios s WHERE s.cpf = p.cpf);
-- Atenção: o EXCEPT elimina repetidos, o NOT EXISTS não.
```

---

## 🟣 Exercícios (múltipla escolha)

### 1) EXPLAIN em UNION

Por que `UNION` pode ser mais custoso que `UNION ALL`?

A) Porque executa deduplicação global.
B) Porque executa CROSS JOIN internamente.
C) Porque cria índices temporários automaticamente.
D) Porque exige FULL JOIN entre tabelas.

✅ **Resposta:** A

---

### 2) UNION ALL

Quando usar `UNION ALL` no lugar de `UNION`?

A) Sempre, porque é mais rápido.
B) Quando duplicatas não importam.
C) Quando a tabela é pequena.
D) Quando há ORDER BY no final.

✅ **Resposta:** B

---

### 3) INTERSECT em múltiplas colunas

O que retorna?

```sql
SELECT nome, dt_nast FROM pessoas
INTERSECT
SELECT nome, dt_nast FROM pessoas_filial;
```

A) Apenas nomes iguais.
B) Apenas datas de nascimento iguais.
C) Pares (nome, dt_nast) que aparecem em ambas as tabelas.
D) Todos os nomes de pessoas.

✅ **Resposta:** C

---

### 4) Auditoria com EXCEPT

Qual consulta identifica divergências completas de `cpf` e `salario` entre `salarios` e `salarios_filial`?

A)

```sql
SELECT cpf FROM salarios
EXCEPT SELECT cpf FROM salarios_filial;
```

B)

```sql
SELECT cpf, salario FROM salarios
EXCEPT SELECT cpf, salario FROM salarios_filial;
```

C)

```sql
SELECT salario FROM salarios
EXCEPT SELECT salario FROM salarios_filial;
```

D)

```sql
SELECT * FROM salarios FULL JOIN salarios_filial;
```

✅ **Resposta:** B

---

### 5) Reescrevendo EXCEPT

Por que `NOT EXISTS` pode ser melhor que `EXCEPT`?

A) Porque retorna mais resultados.
B) Porque pode usar índices da tabela da subquery.
C) Porque funciona sem colunas em comum.
D) Porque sempre elimina duplicados.

✅ **Resposta:** B

---

### 6) Armadilha com ORDER BY

Qual cuidado deve-se ter ao usar `ORDER BY` em conjunto com `UNION`?

A) O `ORDER BY` só pode aparecer no último SELECT, a menos que cada subquery esteja entre parênteses.
B) O `ORDER BY` é ignorado sempre.
C) O `ORDER BY` precisa estar em todas as subqueries.
D) O PostgreSQL não permite ORDER BY em UNION.

✅ **Resposta:** A

---

## 🛡️ Dicas finais de Guardião

* Use **UNION ALL sempre que duplicados forem aceitáveis** → performance dispara.
* Prefira **EXISTS/NOT EXISTS** a `EXCEPT` em bases muito grandes.
* Em **INTERSECT/EXCEPT**, lembre-se: comparação é feita coluna a coluna.
* Analise sempre com **EXPLAIN ANALYZE** para confirmar custo.
* Evite `ORDER BY` desnecessário em queries com UNION → pode forçar sort global.
* Pense como Guardião: seu papel é **otimizar e proteger a base contra consultas lentas**.

---

## ✔️ Confira a aula 3

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=3 n=sudoers
```

```text
Aula 3, Sudoers  aulas/sudoers/aula-03.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ pessoas_filial tem as 4 pessoas
✅ salarios_filial tem o salário alterado
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=3 n=sudoers
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=3 n=sudoers
make status
```
