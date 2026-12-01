# Aula 06 - Inserção de Dados (INSERT) - Avançado

Nos níveis iniciante e intermediário aprendemos a inserir registros básicos, múltiplos e com tratamento de conflitos.  
Agora vamos avançar para técnicas usadas em **cargas de dados maiores**, **otimização de performance** e **boas práticas em sistemas críticos**.

---

## 🧱 Prepare as tabelas desta aula

```sql
DROP TABLE IF EXISTS clientes, pedidos;

CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    idade INT
);

CREATE TABLE pedidos (
    id SERIAL PRIMARY KEY,
    cliente_id INT,
    valor NUMERIC(10,2)
);
```

> Estas tabelas **não vêm com o banco**: elas são criadas aqui, para você praticar
> sem mexer nas tabelas do curso. O `DROP TABLE` apaga as de uma aula
> anterior, então dá para refazer este roteiro quantas vezes quiser. Na primeira vez
> o `psql` avisa `table "..." does not exist, skipping`: é normal.

---

## 🚀 Inserção em massa (Bulk Insert)

Para grandes volumes de dados, o método tradicional (`INSERT ... VALUES`) pode ser lento.  
No PostgreSQL, podemos acelerar com:

### 1. Múltiplos registros de uma vez
```sql
INSERT INTO clientes (nome, email, idade)
VALUES
  ('João Almeida', 'joao@email.com', 32),
  ('Carla Dias', 'carla@email.com', 27),
  ('Paulo Nunes', 'paulo@email.com', 41);
```

👉 Evite `INSERT` linha a linha — sempre que possível use **lotes**.

---

### 2. Comando COPY (PostgreSQL)
O `COPY` importa dados diretamente de arquivos para a tabela, muito mais rápido que `INSERT`.  

Primeiro, crie um arquivo de exemplo. O `COPY` também faz o caminho contrário: com `TO`, grava o resultado de uma consulta num arquivo do servidor (aqui, dentro do container):

```sql
COPY (
  SELECT * FROM (VALUES
    ('Bruno Lopes', 'bruno@email.com', 22),
    ('Daniela Reis', 'daniela@email.com', 36)
  ) AS c(nome, email, idade)
) TO '/tmp/clientes.csv'
DELIMITER ','
CSV HEADER;
```

Agora importe o arquivo:

```sql
COPY clientes (nome, email, idade)
FROM '/tmp/clientes.csv'
DELIMITER ','
CSV HEADER;
```

📌 **Quando usar**: para **cargas iniciais** ou grandes importações.  

---

### 3. Inserindo via ferramenta externa (psql)
Outra forma é usar `\copy` no cliente `psql`, que lê o arquivo do lado do cliente e envia ao servidor. O comando vai inteiro numa linha só, e um de cada vez. O primeiro cria o arquivo de exemplo:

```sql
\copy (SELECT 'Elisa Prado' AS nome, 'elisa@email.com' AS email, 45 AS idade) TO '/tmp/mais_clientes.csv' DELIMITER ',' CSV HEADER
```

O segundo importa:

```sql
\copy clientes (nome, email, idade) FROM '/tmp/mais_clientes.csv' DELIMITER ',' CSV HEADER
```

---

## 🔒 Inserções dentro de transações

Ao inserir muitos dados críticos, é boa prática usar transações:

```sql
BEGIN;

INSERT INTO pedidos (cliente_id, valor) VALUES (1, 100.50);
INSERT INTO pedidos (cliente_id, valor) VALUES (2, 200.75);

COMMIT;
```

👉 Se algo der errado no meio, você pode usar `ROLLBACK` para desfazer.  

---

## 🎯 Inserindo com retorno de valores

O PostgreSQL permite retornar dados gerados automaticamente (como IDs):

```sql
INSERT INTO clientes (nome, email, idade)
VALUES ('Fernanda Gomes', 'fernanda@email.com', 29)
RETURNING id;
```

👉 Muito usado em **sistemas transacionais**, para capturar a chave primária recém-criada.  

---

## ⚡ Otimizando cargas massivas

- **Remova índices e constraints antes da carga e recrie depois** (se possível). O PostgreSQL não tem comando para desativar um índice.  
- **Use COPY ao invés de múltiplos INSERTs**.  
- **Particione os dados** em lotes menores em vez de um único arquivo enorme.  
- **Mantenha transações curtas** para evitar bloqueios.  

---

## 🧩 Exemplo prático de carga massiva

Crie o arquivo do lote: Carla, que já está cadastrada, e dois clientes novos.

```sql
COPY (
  SELECT * FROM (VALUES
    ('Carla Dias', 'carla@email.com', 27),
    ('Igor Matos', 'igor@email.com', 33),
    ('Lia Torres', 'lia@email.com', 24)
  ) AS c(nome, email, idade)
) TO '/tmp/clientes_lote.csv' DELIMITER ',' CSV HEADER;
```

Agora a carga:

```sql
-- Cria tabela staging (intermediária)
DROP TABLE IF EXISTS clientes_staging;

CREATE TABLE clientes_staging (
  nome TEXT,
  email TEXT,
  idade INT
);

-- Importa CSV para staging
COPY clientes_staging FROM '/tmp/clientes_lote.csv' DELIMITER ',' CSV HEADER;

-- Insere em lote na tabela final, tratando duplicados
INSERT INTO clientes (nome, email, idade)
SELECT nome, email, idade
FROM clientes_staging
ON CONFLICT (email) DO NOTHING;
```

👉 Essa abordagem evita duplicatas e ainda garante **performance e consistência**. O `psql` responde `COPY 3` e depois `INSERT 0 2`: Carla já estava na tabela e foi ignorada.  

---

## ⚠️ Boas práticas avançadas

- Prefira `COPY` para grandes volumes.  
- Use `RETURNING` para capturar IDs em aplicações.  
- Sempre trate conflitos (`ON CONFLICT` / `UPSERT`).  
- Planeje o **rollback** com transações em operações críticas.  
- Em pipelines de dados, utilize **tabelas staging** para limpeza antes de inserir no destino final.  

---

📺 **Vídeo complementar:**  
[Aula 06 – Inserindo dados no SQL](https://www.youtube.com/watch?v=Hj2rkoiW8WY&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=9)

---

## ✔️ Confira a aula 6

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=6 n=senior
```

```text
Aula 6, Sênior  aulas/senior/aula-06.md

✅ clientes tem os três do INSERT em lote
✅ o COPY trouxe Bruno e Daniela
✅ a importação pelo psql trouxe Elisa
✅ a transação gravou os dois pedidos
✅ o INSERT com RETURNING gravou mais um cliente
✅ o lote trouxe Igor e Lia, sem duplicar Carla

Tudo certo. Marque a aula: make feito e=6 n=senior
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=6 n=senior
make status
```
