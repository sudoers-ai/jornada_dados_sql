Nesta aula, os operadores do SQL chegam ao nível de **otimização, arquitetura e segurança**.
O foco é pensar como *guardião do banco de dados*: não apenas escrever queries, mas usar operadores de forma eficiente e segura em cenários reais.

---

# Aula 4 – Nível Sudoers 🛡️ (Operadores, Performance e Segurança)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `perfis`

---

## 🔧 Operadores em Cenários Avançados

### 1) Índices e operadores
```sql
CREATE INDEX IF NOT EXISTS idx_pessoas_nome_pattern ON pessoas (nome text_pattern_ops);
SELECT * FROM pessoas WHERE nome LIKE 'A%';
-- Usando índice para acelerar LIKE com prefixo.
````

> As tabelas do curso são pequenas: nelas o PostgreSQL costuma ler tudo (`Seq Scan`)
> mesmo quando existe índice. O ganho aparece em tabelas grandes.

---

### 2) JSONB + índices GIN

Crie uma tabela com uma coluna JSONB e uma coluna de array:

```sql
DROP TABLE IF EXISTS perfis;

CREATE TABLE perfis (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    dados JSONB,
    tags TEXT[]
);

INSERT INTO perfis (nome, dados, tags)
VALUES
    ('Anne Frank', '{"cidade": "Recife"}', ARRAY['escritora']),
    ('Edgar Allan Poe', '{"cidade": "São Paulo"}', ARRAY['escritor', 'dados']),
    ('Jadice Denovo', '{"cidade": "São Paulo"}', ARRAY['engenheiro', 'sql']);
```

> A tabela `perfis` **não vem com o banco**: ela é criada aqui, para você praticar
> sem mexer nas tabelas do curso. O `DROP TABLE` apaga a de uma vez anterior, então
> dá para refazer este roteiro quantas vezes quiser. Na primeira vez o `psql` avisa
> `table "perfis" does not exist, skipping`: é normal.

```sql
CREATE INDEX IF NOT EXISTS idx_perfis_dados_gin ON perfis USING gin (dados jsonb_path_ops);

SELECT * FROM perfis
WHERE dados @> '{"cidade":"São Paulo"}';
-- Operador @> (contém) otimizado com índice GIN.
```

---

### 3) Arrays + índices

```sql
CREATE INDEX IF NOT EXISTS idx_perfis_tags ON perfis USING gin (tags);

SELECT * FROM perfis WHERE tags && ARRAY['engenheiro','dados'];
-- Usa operador && (interseção de arrays).
```

---

### 4) Operadores e segurança (SQL Injection)

Errado ❌ (trecho de uma função PL/pgSQL, só para ler: não é para colar no `psql`):

```text
EXECUTE 'SELECT * FROM pessoas WHERE nome = ' || user_input;
```

Correto ✅ (usando operadores + parâmetros):

```sql
PREPARE stmt(text) AS
SELECT * FROM pessoas WHERE nome = $1;
EXECUTE stmt('Anne Frank');
DEALLOCATE stmt;
-- O valor vai separado do comando: nunca é lido como SQL.
-- DEALLOCATE apaga o stmt, para você poder repetir o bloco.
```

---

### 5) Operadores + tuning em EXPLAIN

```sql
EXPLAIN ANALYZE
SELECT * FROM pessoas
WHERE dt_nast BETWEEN '1900-01-01' AND '1990-12-31'
  AND nome ~ '^A.*';
-- Avaliar custo do operador regex + filtro de intervalo.
```

---

### 6) Reescrevendo operadores para performance

```sql
-- Pesado (regex sem índice)
SELECT * FROM pessoas WHERE nome ~* '.*sid.*';

-- Melhor (LIKE com prefixo, que pode usar o índice do item 1)
SELECT * FROM pessoas WHERE nome LIKE 'Sid%';
```

> O `ILIKE` ignora maiúsculas e minúsculas, mas **não** usa o índice do item 1.

---

## 🟣 Exercícios (múltipla escolha)

### 1) Índices com LIKE

Qual consulta pode usar índice de prefixo (`text_pattern_ops`)?

A) `SELECT * FROM pessoas WHERE nome LIKE 'A%';`
B) `SELECT * FROM pessoas WHERE nome LIKE '%a';`
C) `SELECT * FROM pessoas WHERE nome ILIKE '%a%';`
D) `SELECT * FROM pessoas WHERE nome ~ 'a$';`

✅ **Resposta:** A

---

### 2) JSONB + GIN

Qual consulta aproveita melhor um índice GIN sobre uma coluna JSONB?

A)

```sql
SELECT * FROM perfis
WHERE dados @> '{"cidade":"São Paulo"}';
```

B)

```sql
SELECT dados->>'cidade' FROM perfis;
```

C)

```sql
SELECT * FROM perfis WHERE CAST(dados->>'cidade' AS text) = 'São Paulo';
```

D)

```sql
SELECT * FROM perfis WHERE dados = 'São Paulo';
```

✅ **Resposta:** A

> *Nota:* C traz as mesmas linhas, mas não usa o índice GIN.

---

### 3) Arrays com GIN

Qual operador verifica se dois arrays possuem interseção?

A) O operador `@>`
B) O operador `<@`
C) O operador `&&`
D) O operador `=`

✅ **Resposta:** C

---

### 4) Segurança

Por que evitar concatenar strings para montar consultas?

A) Porque deixa a query mais lenta.
B) Porque pode gerar SQL Injection.
C) Porque impede o uso de índices.
D) Porque o PostgreSQL não permite.

✅ **Resposta:** B

---

### 5) Regex vs ILIKE

Qual opção é mais eficiente para buscar nomes que **começam** com "Sid"?

A) `SELECT * FROM pessoas WHERE nome ~* '.*Sid.*';`
B) `SELECT * FROM pessoas WHERE nome ILIKE 'Sid%';`
C) `SELECT * FROM pessoas WHERE nome LIKE '%Sid%';`
D) `SELECT * FROM pessoas WHERE nome REGEXP 'Sid';`

✅ **Resposta:** B

> *Nota:* A e C trazem as mesmas linhas neste banco, mas procuram "Sid" em **qualquer
> posição** do nome. `REGEXP` não existe no PostgreSQL.

---

### 6) EXPLAIN ANALYZE

Para que serve `EXPLAIN ANALYZE` em queries com operadores?

A) Mostrar apenas os resultados.
B) Explicar a query sem executá-la.
C) Executar e mostrar plano real de execução + tempo/custo.
D) Criar índices automaticamente.

✅ **Resposta:** C

---

## 🛡️ Dicas Finais de Guardião

* Use **índices especializados (GIN, BTREE, text\_pattern\_ops)** para dar poder real aos operadores.
* **Regex e LIKE com `%` no início quebram índices** – prefira prefixos.
* Em JSON/arrays, operadores como `@>`, `<@`, `&&` só brilham de verdade com índices GIN.
* Sempre valide entrada de usuário e use **consultas parametrizadas**.
* Pense como Guardião: não basta saber os operadores — é preciso usá-los de forma **eficiente, segura e escalável**.

---

## ✔️ Confira a aula 4

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=4 n=sudoers
```

```text
Aula 4, Sudoers  aulas/sudoers/aula-04.md

✅ pessoas: 11 linhas, como vieram
✅ o índice para LIKE existe
✅ perfis tem 3 registros e o índice GIN do JSON
✅ o índice GIN do array existe
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=4 n=sudoers
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=4 n=sudoers
make status
```
