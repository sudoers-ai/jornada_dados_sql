# Aula 08 - Remoção de Dados (DELETE) - Nível Avançado

Nos níveis iniciante e intermediário aprendemos a remover registros simples e condicionais.  
Agora, no nível **Avançado**, vamos explorar técnicas que envolvem **remoções em massa, uso de CTEs e joins entre tabelas**.

---

## 🧱 Prepare as tabelas desta aula

```sql
DROP TABLE IF EXISTS logs, clientes, pedidos, entregas;

CREATE TABLE logs (
    id SERIAL PRIMARY KEY,
    mensagem TEXT,
    data_registro DATE
);

CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    ultima_compra DATE
);

CREATE TABLE pedidos (
    id SERIAL PRIMARY KEY,
    valor NUMERIC(10,2)
);

CREATE TABLE entregas (
    id_pedido INT,
    status VARCHAR(20)
);

-- Um log por dia, de 01/01/2023 a 31/12/2025
INSERT INTO logs (mensagem, data_registro)
SELECT 'acesso ' || n, DATE '2023-01-01' + n
FROM generate_series(0, 1095) AS n;

INSERT INTO clientes (nome, ultima_compra)
VALUES
    ('Maria Silva', CURRENT_DATE - 30),
    ('Ana Costa', CURRENT_DATE - 400),
    ('João Souza', CURRENT_DATE - 1200);

INSERT INTO pedidos (valor)
VALUES (100.50), (200.75), (80.00);

INSERT INTO entregas
VALUES
    (1, 'ENTREGUE'),
    (2, 'CANCELADO'),
    (3, 'ENTREGUE');
```

> Estas tabelas **não vêm com o banco**: elas são criadas aqui, para você praticar
> sem mexer nas tabelas do curso. O `DROP TABLE` apaga as de uma aula
> anterior, então dá para refazer este roteiro quantas vezes quiser. Na primeira vez
> o `psql` avisa `table "..." does not exist, skipping`: é normal.

---

## 🔥 Remoção em massa

Para excluir grandes quantidades de dados de uma só vez:

```sql
DELETE FROM logs
WHERE data_registro < '2024-01-01';
```

👉 Remove todos os registros de log anteriores a 2024 (`DELETE 365`).  
⚠️ Operações assim podem ser pesadas — sempre teste antes.

---

## 🧩 Usando CTE (Common Table Expression)

As CTEs ajudam a organizar remoções complexas:

```sql
WITH clientes_inativos AS (
    SELECT id
    FROM clientes
    WHERE ultima_compra < CURRENT_DATE - INTERVAL '2 years'
)
DELETE FROM clientes
WHERE id IN (SELECT id FROM clientes_inativos);
```

👉 Remove todos os clientes que não compram há mais de 2 anos (aqui, só João).

---

## 🔗 DELETE com JOIN (dependendo do SGBD)

Alguns bancos permitem `DELETE` diretamente com `JOIN`:

```sql
DELETE FROM pedidos p
USING entregas e
WHERE p.id = e.id_pedido
AND e.status = 'CANCELADO';
```

👉 Remove pedidos relacionados a entregas canceladas (aqui, só o pedido 2).

No PostgreSQL usamos `USING`, enquanto no MySQL é aceito `DELETE ... JOIN`.

---

## 📊 Estratégias de performance

- **Rodar em lotes:** evite apagar milhões de registros de uma vez.  
  ```sql
  DELETE FROM logs
  WHERE id IN (
    SELECT id FROM logs
    WHERE data_registro < '2025-01-01'
    LIMIT 100
  );
  ```
  O `DELETE` do PostgreSQL não aceita `LIMIT`; por isso ele fica na subconsulta. Repita o comando até aparecer `DELETE 0`. Em tabelas grandes, use lotes maiores (10000, por exemplo).  
- **Remover índices e recriar depois** em remoções massivas (quando possível). O PostgreSQL não tem comando para desabilitar um índice; o ganho aparece na limpeza (`VACUUM`).  
- **Vacuum/Analyze (PostgreSQL):** o `VACUUM` libera o espaço das linhas apagadas para a própria tabela reaproveitar; quem devolve espaço ao disco é o `VACUUM FULL`, que bloqueia a tabela. O `ANALYZE` atualiza as estatísticas.  
- **Particionamento:** facilita remoção de blocos inteiros de dados antigos.  

---

## ⚠️ Boas práticas avançadas

- Sempre rode operações grandes dentro de **transações (`BEGIN/COMMIT`)** para garantir rollback.  
- Prefira **CTEs e subconsultas** em vez de listas manuais de IDs.  
- Em ambientes críticos, avalie o uso de **soft delete** (marcar como inativo) em vez de apagar fisicamente.  

---

📺 **Vídeo complementar:**  
[Aula 08 – Removendo dados no SQL](https://www.youtube.com/watch?v=qQ4PyIbYOnk&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=11) 

---

## ✔️ Confira a aula 8

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=8 n=senior
```

```text
Aula 8, Sênior  aulas/senior/aula-08.md

✅ não há log anterior a 2024
✅ João, sem compras há mais de dois anos, foi removido
✅ o pedido da entrega cancelada foi removido
✅ pelo menos um lote de 100 logs de 2024 foi removido

Tudo certo. Marque a aula: make feito e=8 n=senior
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=8 n=senior
make status
```
