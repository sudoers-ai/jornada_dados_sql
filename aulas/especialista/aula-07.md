# Aula 07 - Atualização de Dados (UPDATE) - Nível Especialista

Nos níveis anteriores aprendemos como usar `UPDATE` de forma básica, intermediária e avançada.  
No **nível Especialista**, o foco está em **performance, controle transacional e boas práticas em cenários de grande escala**.

---

## 🧰 Antes de começar: as tabelas desta aula

```sql
DROP TABLE IF EXISTS clientes, pedidos, estoque, vendas;

CREATE TABLE clientes (
    id INT PRIMARY KEY,
    nome VARCHAR(100),
    ativo BOOLEAN,
    ultima_compra DATE
);

CREATE TABLE pedidos (
    id INT PRIMARY KEY,
    cliente_id INT NOT NULL,
    status VARCHAR(20),
    valor NUMERIC(10,2),
    data DATE
);

CREATE TABLE estoque (
    produto_id INT PRIMARY KEY,
    quantidade INT
);

CREATE TABLE vendas (
    produto_id INT,
    qtde_vendida INT,
    data_venda DATE
);

INSERT INTO clientes VALUES
    (1, 'Maria Silva', TRUE, CURRENT_DATE),
    (2, 'João Souza', TRUE, '2020-05-10'),
    (3, 'Ana Costa', TRUE, CURRENT_DATE);

INSERT INTO pedidos VALUES
    (1, 1, 'PENDENTE', 100.00, '2024-11-20'),
    (2, 1, 'PENDENTE', 200.00, '2025-02-15'),
    (3, 2, 'PENDENTE', 300.00, '2025-03-01');

INSERT INTO estoque VALUES (10, 50), (20, 80);

INSERT INTO vendas VALUES
    (10, 3, CURRENT_DATE),
    (10, 2, CURRENT_DATE),
    (20, 1, CURRENT_DATE);
```

> Estas tabelas **não vêm com o banco**: elas são criadas aqui, para você praticar sem
> mexer nas tabelas do curso. O `DROP TABLE` apaga as de uma aula anterior, então dá para
> refazer este roteiro quantas vezes quiser. Se uma tabela ainda não existe, o `psql`
> avisa `table "clientes" does not exist, skipping`: é normal.

---

## 🔒 Atualizações em transações

Em cenários críticos, é importante garantir que várias atualizações aconteçam de forma **atômica** (ou tudo é aplicado, ou nada é aplicado).

```sql
BEGIN;

UPDATE pedidos
SET status = 'PROCESSADO'
WHERE data < '2025-01-01';

UPDATE clientes
SET ativo = FALSE
WHERE id NOT IN (SELECT DISTINCT cliente_id FROM pedidos);

COMMIT;
```

👉 Se algo falhar no meio, você pode usar `ROLLBACK` para desfazer tudo.

---

## ⚡ Estratégias de performance

1. **Evite atualizar milhões de linhas de uma só vez** → prefira rodar em lotes (ex.: 10.000 registros por execução).  
2. **Remova índices e constraints antes e recrie depois** se for uma carga massiva (o PostgreSQL não desabilita um índice).  
3. **Use particionamento de tabelas** para limitar o escopo das atualizações.  
4. **Execute VACUUM/ANALYZE** em PostgreSQL após grandes operações para reaproveitar o espaço das linhas antigas e otimizar planos de execução.  

---

## 📊 Atualização com CTE em massa

```sql
WITH novos_valores AS (
    SELECT id, valor * 1.05 AS valor_corrigido
    FROM pedidos
    WHERE status = 'PENDENTE'
)
UPDATE pedidos p
SET valor = nv.valor_corrigido
FROM novos_valores nv
WHERE p.id = nv.id;
```

👉 Atualização massiva, mas de forma organizada e performática.

---

## 🔗 Atualizações complexas com múltiplas tabelas

```sql
UPDATE estoque e
SET quantidade = e.quantidade - v.total
FROM (
    SELECT produto_id, SUM(qtde_vendida) AS total
    FROM vendas
    WHERE data_venda = CURRENT_DATE
    GROUP BY produto_id
) v
WHERE e.produto_id = v.produto_id;
```

👉 Aqui o estoque é atualizado com as vendas do dia. O `SUM` é necessário: se o produto
tiver duas vendas, o `UPDATE ... FROM` direto na `vendas` descontaria só uma delas.

```sql
SELECT * FROM estoque ORDER BY produto_id;
```

---

## 🧩 Atualizações agendadas

Em pipelines ETL/ELT é comum rodar atualizações periódicas:

```sql
UPDATE clientes
SET ativo = FALSE
WHERE ultima_compra < CURRENT_DATE - INTERVAL '2 years';
```

👉 Marca como inativos clientes que não compram há mais de 2 anos.

---

## ⚠️ Boas práticas de especialista

- Sempre rode grandes atualizações em **transações**.  
- Se possível, faça **backup ou snapshot** antes da execução.  
- Use **monitoramento de locks** para evitar gargalos.  
- Avalie a possibilidade de **MERGE/UPSERT** quando envolver múltiplas tabelas.  
- Teste a query com `EXPLAIN` antes de executar em massa.  

---


📺 **Vídeo complementar:**  
[Aula 07 – Atualizando dados no SQL](https://www.youtube.com/watch?v=u8C4WDZ1y5s&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=10) 

---

## ✔️ Confira a aula 7

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=7 n=especialista
```

```text
Aula 7, Especialista  aulas/especialista/aula-07.md

✅ a transação processou o pedido 1
✅ os pedidos de 2025 foram reajustados, e o pedido 1 continua em 100
✅ o estoque desceu com a soma das vendas, cada produto com as suas
✅ João, sem compras recentes, está inativo, e Maria continua ativa

Tudo certo. Marque a aula: make feito e=7 n=especialista
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=7 n=especialista
make status
```
