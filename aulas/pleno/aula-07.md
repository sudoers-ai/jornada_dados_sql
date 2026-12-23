# Aula 07 - Atualização de Dados (UPDATE) - Nível Intermediário

No nível iniciante vimos como atualizar registros simples.  
Agora vamos aprender a aplicar o `UPDATE` em situações mais poderosas, usando **condições, expressões, operadores e múltiplas colunas**.

---

## 🚀 Prepare as tabelas

Crie as tabelas `clientes` e `produtos`, já com alguns registros:

```sql
DROP TABLE IF EXISTS clientes;
DROP TABLE IF EXISTS produtos;

CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(100),
    idade INT,
    dt_nast DATE,
    ativo BOOLEAN
);

INSERT INTO clientes (nome, email, idade, dt_nast, ativo)
VALUES
    ('Carlos Silva', 'carlos@email.com', 45, '1981-03-20', TRUE),
    ('Maria Silva', 'maria@email.com', 28, '1997-12-02', TRUE),
    ('Ana Costa', 'ana@email.com', 25, '2001-01-10', TRUE),
    ('João Souza', 'joao@email.com', 52, '1974-09-30', FALSE);

CREATE TABLE produtos (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    categoria VARCHAR(50),
    preco NUMERIC(10,2)
);

INSERT INTO produtos (nome, categoria, preco)
VALUES
    ('Notebook', 'Eletrônicos', 3500.00),
    ('Fone de ouvido', 'Eletrônicos', 200.00),
    ('Caderno', 'Papelaria', 15.00);
```

> As tabelas `clientes` e `produtos` **não vêm com o banco**: elas são criadas aqui, para você
> praticar sem mexer nas tabelas do curso. O `DROP TABLE` apaga as de uma aula
> anterior, então dá para refazer este roteiro quantas vezes quiser. Na primeira vez
> o `psql` avisa `table "clientes" does not exist, skipping`: é normal.

---

## 🔄 Atualizando várias colunas

É possível alterar mais de uma coluna de uma vez:

```sql
UPDATE clientes
SET nome = 'Maria Souza',
    email = 'maria.souza@email.com',
    idade = 29
WHERE id = 2;
```

---

## 🎯 Atualizações condicionais

Podemos usar operadores lógicos (`AND`, `OR`, `NOT`) no `WHERE`:

```sql
UPDATE clientes
SET ativo = FALSE
WHERE idade > 40 AND ativo = TRUE;
```

👉 Aqui, apenas clientes **com mais de 40 anos** e **ainda ativos** serão desativados. O `psql` responde `UPDATE 1`: é Carlos, porque João já estava inativo.

---

## 🧮 Atualizando com expressões

Você pode calcular novos valores no próprio `UPDATE`:

```sql
UPDATE clientes
SET idade = idade + 1
WHERE EXTRACT(MONTH FROM dt_nast) = 1;
```

👉 Todos os clientes que fazem aniversário em janeiro terão a idade atualizada automaticamente.  

---

## 🔧 Usando operadores no UPDATE

```sql
UPDATE produtos
SET preco = preco * 1.1
WHERE categoria = 'Eletrônicos';
```

👉 Todos os produtos da categoria **Eletrônicos** tiveram o preço aumentado em **10%**.  

---

## 🧩 Usando funções

```sql
UPDATE clientes
SET nome = UPPER(nome)
WHERE ativo = TRUE;
```

👉 Converte o nome de todos os clientes ativos para **maiúsculo**.  

---

## ⚠️ Boas práticas intermediárias

- Teste sua condição `WHERE` primeiro com um `SELECT`.  
- Evite atualizar grandes volumes sem índices (isso pode travar a tabela).  
- Para cálculos, prefira atualizar em lote com expressões ao invés de linha a linha.  

---


📺 **Vídeo complementar:**  
[Aula 07 – Atualizando dados no SQL](https://www.youtube.com/watch?v=u8C4WDZ1y5s&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=10) 

---

## ✔️ Confira a aula 7

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=7 n=pleno
```

```text
Aula 7, Pleno  aulas/pleno/aula-07.md

✅ a cliente 2 mudou de nome e de email
✅ Carlos, com mais de 40 anos, está inativo
✅ Ana, que faz aniversário em janeiro, ficou um ano mais velha, e só ela
✅ os eletrônicos subiram de preço, e a papelaria não
✅ só os nomes dos clientes ativos estão em maiúsculas

Tudo certo. Marque a aula: make feito e=7 n=pleno
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=7 n=pleno
make status
```
