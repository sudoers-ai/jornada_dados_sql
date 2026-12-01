# Aula 08 - Remoção de Dados (DELETE) - Nível Intermediário

No nível iniciante vimos como remover registros simples.  
Agora, no nível **Intermediário**, vamos aprender a aplicar o `DELETE` de forma mais precisa, usando **condições lógicas, múltiplos filtros e relações entre tabelas**.

---

## 🚀 Prepare as tabelas

Crie as tabelas `clientes` e `pedidos`, já com alguns registros:

```sql
DROP TABLE IF EXISTS pedidos;
DROP TABLE IF EXISTS clientes;

CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    idade INT,
    ativo BOOLEAN
);

INSERT INTO clientes (nome, idade, ativo)
VALUES
    ('Maria Silva', 28, TRUE),
    ('Ana Costa', 25, TRUE),
    ('João Souza', 52, FALSE),
    ('Pedro Lima', 45, TRUE),
    ('Lucas Rocha', 35, TRUE);

CREATE TABLE pedidos (
    id SERIAL PRIMARY KEY,
    cliente_id INT NOT NULL,
    valor NUMERIC(10,2),
    status VARCHAR(20)
);

INSERT INTO pedidos (cliente_id, valor, status)
VALUES
    (1, 150.00, 'PAGO'),
    (1, 5.00, 'PAGO'),
    (2, 60.00, 'PAGO'),
    (4, 80.00, 'CANCELADO'),
    (4, 300.00, 'PAGO');
```

> As tabelas `pedidos` e `clientes` **não vêm com o banco**: elas são criadas aqui, para você
> praticar sem mexer nas tabelas do curso. O `DROP TABLE` apaga as de uma aula
> anterior, então dá para refazer este roteiro quantas vezes quiser. Na primeira vez
> o `psql` avisa `table "pedidos" does not exist, skipping`: é normal.

---

## 🔄 Removendo com múltiplas condições

Você pode combinar operadores lógicos (`AND`, `OR`, `NOT`) para filtrar melhor os registros a serem removidos:

```sql
DELETE FROM clientes
WHERE idade > 40 AND ativo = FALSE;
```

👉 Remove todos os clientes **inativos** com mais de 40 anos. O `psql` responde `DELETE 1`: é João. Pedro tem mais de 40, mas está ativo.

---

## 🧩 Removendo com operadores relacionais

```sql
DELETE FROM pedidos
WHERE valor < 10 OR status = 'CANCELADO';
```

👉 Remove todos os pedidos com valor menor que 10 **ou** que já foram cancelados.

---

## 🔗 Remoção baseada em outra tabela (subconsulta)

É possível usar subqueries para decidir quais registros serão apagados:

```sql
DELETE FROM clientes
WHERE id NOT IN (SELECT DISTINCT cliente_id FROM pedidos);
```

👉 Remove todos os clientes que **nunca realizaram pedidos**: só Lucas.

---

## ⚠️ Boas práticas intermediárias

- Sempre valide sua condição com `SELECT` antes de executar o `DELETE`.  
- Prefira subconsultas ao invés de apagar manualmente linha a linha.  
- Se houver relacionamentos, **verifique constraints de chave estrangeira** — alguns SGBDs bloqueiam remoção se houver dependências.  
- Considere usar **DELETE lógico** (ex.: `UPDATE ativo = FALSE`) em sistemas que precisam manter histórico.  

---

📺 **Vídeo complementar:**  
[Aula 08 – Removendo dados no SQL](https://www.youtube.com/watch?v=qQ4PyIbYOnk&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=11) 

---

## ✔️ Confira a aula 8

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=8 n=pleno
```

```text
Aula 8, Pleno  aulas/pleno/aula-08.md

✅ João, inativo e com mais de 40 anos, foi removido
✅ só sobraram os pedidos 1, 3 e 5
✅ Lucas, que não tem pedido, foi removido

Tudo certo. Marque a aula: make feito e=8 n=pleno
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=8 n=pleno
make status
```
