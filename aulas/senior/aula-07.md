# Aula 07 - Atualização de Dados (UPDATE) - Nível Avançado

Nos níveis iniciante e intermediário aprendemos a atualizar registros simples e condicionais.  
Agora, no nível **Avançado**, vamos explorar técnicas que envolvem **subconsultas, CTEs, CASE e manipulação de múltiplas tabelas**.

---

## 🧱 Prepare as tabelas desta aula

```sql
DROP TABLE IF EXISTS clientes, atualizacoes, produtos, pedidos, entregas;

CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(100),
    idade INT,
    categoria VARCHAR(20)
);

CREATE TABLE atualizacoes (
    id_cliente INT,
    novo_email VARCHAR(100)
);

CREATE TABLE produtos (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    categoria VARCHAR(50),
    preco NUMERIC(10,2)
);

CREATE TABLE pedidos (
    id SERIAL PRIMARY KEY,
    status VARCHAR(20)
);

CREATE TABLE entregas (
    id_pedido INT,
    data_entrega DATE
);

INSERT INTO clientes (nome, email, idade)
VALUES
    ('Maria Silva', 'maria@email.com', 16),
    ('Ana Costa', 'ana@email.com', 35),
    ('João Souza', 'joao@email.com', 64);

INSERT INTO atualizacoes
VALUES
    (1, 'maria.silva@email.com'),
    (3, 'joao.souza@email.com');

INSERT INTO produtos (nome, categoria, preco)
VALUES
    ('Notebook', 'Eletrônicos', 3000.00),
    ('Fone', 'Eletrônicos', 150.00),
    ('Cadeira', 'Móveis', 480.00);

INSERT INTO pedidos (status)
VALUES ('ENVIADO'), ('ENVIADO'), ('ENVIADO');

INSERT INTO entregas
VALUES
    (1, '2026-03-10'),
    (2, NULL);
```

> Estas tabelas **não vêm com o banco**: elas são criadas aqui, para você praticar
> sem mexer nas tabelas do curso. O `DROP TABLE` apaga as de uma aula
> anterior, então dá para refazer este roteiro quantas vezes quiser. Na primeira vez
> o `psql` avisa `table "..." does not exist, skipping`: é normal.

---

## 🔎 Atualizando com subconsulta

É possível usar os resultados de outra tabela para atualizar dados:

```sql
UPDATE clientes
SET email = (
    SELECT novo_email
    FROM atualizacoes
    WHERE atualizacoes.id_cliente = clientes.id
)
WHERE id IN (SELECT id_cliente FROM atualizacoes);
```

👉 Aqui os emails da tabela `clientes` são atualizados com os novos valores vindos de `atualizacoes`.

---

## 🧮 Atualizando com CASE

O `CASE` permite aplicar regras diferentes na mesma atualização:

```sql
UPDATE clientes
SET categoria = CASE
    WHEN idade < 18 THEN 'Jovem'
    WHEN idade BETWEEN 18 AND 59 THEN 'Adulto'
    ELSE 'Sênior'
END;
```

👉 Classifica clientes em faixas etárias sem precisar de múltiplos `UPDATE`. Aqui a falta do `WHERE` é de propósito: a regra vale para todos.

---

## 📊 Atualização com CTE (Common Table Expression)

CTEs ajudam a organizar atualizações mais complexas:

```sql
WITH novos_precos AS (
    SELECT id, preco * 1.1 AS preco_corrigido
    FROM produtos
    WHERE categoria = 'Eletrônicos'
)
UPDATE produtos p
SET preco = np.preco_corrigido
FROM novos_precos np
WHERE p.id = np.id;
```

👉 A lógica de cálculo fica isolada no `WITH`, deixando o código mais claro e reutilizável.

---

## 🔗 Atualizando com JOIN (dependendo do SGBD)

Alguns SGBDs permitem `UPDATE` com `JOIN` diretamente. No PostgreSQL, a outra tabela vai no `FROM`:

```sql
UPDATE pedidos p
SET status = 'ENTREGUE'
FROM entregas e
WHERE p.id = e.id_pedido
AND e.data_entrega IS NOT NULL;
```

👉 Atualiza o status dos pedidos com base na tabela `entregas`. O `psql` responde `UPDATE 1`: só o pedido 1 tem data de entrega.

---

## ⚠️ Boas práticas avançadas

- Prefira **CTEs** para deixar atualizações complexas mais legíveis.  
- Sempre valide o resultado com um `SELECT` antes de aplicar.  
- Em atualizações pesadas, rode em **transações** para permitir `ROLLBACK`.  
- Para múltiplas tabelas, documente bem a lógica de dependência.  

---

📺 **Vídeo complementar:**  
[Aula 07 – Atualizando dados no SQL](https://www.youtube.com/watch?v=u8C4WDZ1y5s&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=10) 

---

## ✔️ Confira a aula 7

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=7 n=senior
```

```text
Aula 7, Sênior  aulas/senior/aula-07.md

✅ os emails vieram da tabela atualizacoes, e o de Ana não mudou
✅ cada cliente tem a sua faixa etária
✅ os eletrônicos subiram de preço, e os móveis não
✅ só o pedido 1 está como ENTREGUE

Tudo certo. Marque a aula: make feito e=7 n=senior
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=7 n=senior
make status
```
