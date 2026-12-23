# Aula 08 - Remoção de Dados (DELETE) - Nível Especialista

Até aqui vimos como usar o `DELETE` em situações simples, intermediárias e avançadas.  
No nível **Especialista**, o objetivo é entender como lidar com **grandes volumes de dados, tuning de performance e governança em ambientes de produção**.

---

## 🧰 Antes de começar: as tabelas desta aula

```sql
DROP TABLE IF EXISTS clientes, pedidos, logs_2023, logs_2024, logs, staging_clientes;

CREATE TABLE clientes (
    id INT PRIMARY KEY,
    nome VARCHAR(100)
);

CREATE TABLE pedidos (
    id INT PRIMARY KEY,
    cliente_id INT NOT NULL,
    status VARCHAR(20),
    data_pedido DATE
);

CREATE TABLE logs (
    id INT,
    mensagem TEXT,
    data_registro DATE
) PARTITION BY RANGE (data_registro);

CREATE TABLE logs_2023 PARTITION OF logs
FOR VALUES FROM ('2023-01-01') TO ('2024-01-01');

CREATE TABLE logs_2024 PARTITION OF logs
FOR VALUES FROM ('2024-01-01') TO ('2025-01-01');

CREATE TABLE staging_clientes (
    id INT,
    nome VARCHAR(100)
);

INSERT INTO clientes VALUES (1, 'Maria Silva'), (2, 'João Souza'), (3, 'Ana Costa');

INSERT INTO pedidos VALUES
    (1, 1, 'ENTREGUE', '2023-06-10'),
    (2, 2, 'ENTREGUE', '2024-02-15'),
    (3, 3, 'CANCELADO', '2024-03-01');

INSERT INTO logs VALUES
    (1, 'login', '2023-05-01'),
    (2, 'erro', '2023-08-20'),
    (3, 'login', '2024-01-15');

INSERT INTO staging_clientes VALUES (1, 'Maria Silva'), (2, 'João Souza');
```

> Estas tabelas **não vêm com o banco**: elas são criadas aqui, para você praticar sem
> mexer nas tabelas do curso. O `DROP TABLE` apaga as de uma aula anterior, então dá para
> refazer este roteiro quantas vezes quiser. Se uma tabela ainda não existe, o `psql`
> avisa `table "clientes" does not exist, skipping`: é normal.

---

## 🔒 Remoções com transações

Sempre que múltiplos deletes forem executados em conjunto, use **transações** para garantir atomicidade:

```sql
BEGIN;

DELETE FROM pedidos
WHERE data_pedido < '2024-01-01';

DELETE FROM clientes
WHERE id NOT IN (SELECT DISTINCT cliente_id FROM pedidos);

COMMIT;
```

👉 Se algo falhar, é possível usar `ROLLBACK` para desfazer tudo.

---

## 📊 Estratégias para grandes volumes

1. **Rodar em lotes (batch delete)**  
   ```sql
   DELETE FROM logs
   WHERE id IN (
       SELECT id FROM logs
       WHERE data_registro < '2024-01-01'
       LIMIT 10000
   );
   ```
   👉 Evita bloqueios longos e melhora a performance. O PostgreSQL não tem `DELETE ... LIMIT`:
   o `LIMIT` vai na subquery, e você repete o comando até ele responder `DELETE 0`.  

2. **Particionamento de tabelas**  
   Em tabelas gigantes, particionar por data facilita a limpeza:  
   ```sql
   DROP TABLE logs_2023; -- remove toda a partição de uma vez
   ```

3. **Truncate em staging tables**  
   Se a ideia é apagar **todos os registros**, prefira `TRUNCATE` (mais rápido que `DELETE`):  
   ```sql
   TRUNCATE TABLE staging_clientes;
   ```

---

## 🧩 Remoções com CTEs para maior clareza

```sql
WITH pedidos_antigos AS (
    SELECT id FROM pedidos WHERE status = 'CANCELADO'
)
DELETE FROM pedidos
WHERE id IN (SELECT id FROM pedidos_antigos);
```

👉 Deixa claro quais registros serão removidos antes da execução.

---

## ⚡ Tuning e performance

- **Remover índices antes e recriá-los depois** de exclusões massivas pode acelerar o processo (o PostgreSQL não desabilita um índice).  
- **Executar VACUUM/ANALYZE (PostgreSQL)** para reaproveitar o espaço após deletes.  
- **Monitorar locks e deadlocks** — um delete grande segura as linhas apagadas até o fim da transação.  
- **Separar deletes em janelas de manutenção** para não impactar usuários.  

---

## 🛡️ Governança e boas práticas de especialista

- Prefira **soft delete** (marcar registros como inativos) quando for necessário manter histórico.  
- Documente todas as remoções críticas (auditoria).  
- Em sistemas financeiros ou regulados, **DELETE físico pode ser proibido**.  
- Avalie sempre se não é melhor arquivar (mover para uma tabela de histórico) ao invés de apagar.  

---

📺 **Vídeo complementar:**  
[Aula 08 – Removendo dados no SQL](https://www.youtube.com/watch?v=qQ4PyIbYOnk&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=11) 

---

## ✔️ Confira a aula 8

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=8 n=especialista
```

```text
Aula 8, Especialista  aulas/especialista/aula-08.md

✅ a transação removeu o cliente 1 e os pedidos dele
✅ os logs anteriores a 2024 saíram, e a partição logs_2023 também
✅ staging_clientes foi esvaziada pelo TRUNCATE
✅ o pedido 3 foi removido pela CTE

Tudo certo. Marque a aula: make feito e=8 n=especialista
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=8 n=especialista
make status
```
