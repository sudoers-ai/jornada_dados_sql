# Aula 06 - Inserção de Dados (INSERT)

Nesta aula vamos aprender como **inserir registros em tabelas** usando o comando `INSERT`.  
Esse é um dos comandos mais usados do subconjunto **DML (Data Manipulation Language)**.

---

## 📝 Estrutura básica do INSERT

O comando `INSERT` adiciona novos registros em uma tabela.  
Sua sintaxe geral é:

```text
INSERT INTO nome_tabela (coluna1, coluna2, coluna3, ...)
VALUES (valor1, valor2, valor3, ...);
```

### 📌 Pontos importantes:
1. O número de colunas deve **bater** com o número de valores.  
2. Os tipos de dados precisam ser **compatíveis** (não tente inserir texto em um campo numérico).  
3. Strings sempre ficam entre aspas simples (`'texto'`).  

---

## 🚀 Exemplo prático

Crie a tabela `clientes`:

```sql
DROP TABLE IF EXISTS clientes;

CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(100),
    idade INT
);
```

> A tabela `clientes` **não vem com o banco**: ela é criada aqui, para você praticar
> sem mexer nas tabelas do curso. O `DROP TABLE` apaga a `clientes` de uma aula
> anterior, então dá para refazer este roteiro quantas vezes quiser. Na primeira vez
> o `psql` avisa `table "clientes" does not exist, skipping`: é normal.

### Inserindo um cliente:
```sql
INSERT INTO clientes (nome, email, idade)
VALUES ('Maria Silva', 'maria@email.com', 28);
```

👉 Aqui, o campo `id` não foi informado porque ele é `SERIAL` (auto-incremento).

---

## 🔄 Inserindo múltiplos registros

Você pode inserir vários registros de uma vez:

```sql
INSERT INTO clientes (nome, email, idade)
VALUES 
    ('João Souza', 'joao@email.com', 32),
    ('Ana Costa', 'ana@email.com', 25),
    ('Pedro Lima', 'pedro@email.com', 40);
```

---

## ⚡ Inserindo em todas as colunas

Se você for preencher **todas as colunas**, pode omitir a lista de colunas:

```sql
INSERT INTO clientes
VALUES (DEFAULT, 'Lucas Rocha', 'lucas@email.com', 35);
```

📌 Aqui usamos `DEFAULT` para a coluna `id` (auto-incremento).  

---

## 🎯 Inserindo a partir de SELECT

É possível inserir dados de outra tabela, sem precisar escrever `VALUES` manualmente.

Primeiro, crie a tabela de destino, com as mesmas colunas de `clientes`:

```sql
DROP TABLE IF EXISTS clientes_backup;

CREATE TABLE clientes_backup (LIKE clientes);
```

Agora copie:

```sql
INSERT INTO clientes_backup (id, nome, email, idade)
SELECT id, nome, email, idade
FROM clientes
WHERE idade > 30;
```

👉 Isso é útil para **migrar ou copiar dados**. O `psql` responde `INSERT 0 3`: três
clientes têm mais de 30 anos.

---

## ⚠️ Boas práticas

- Sempre indique os nomes das colunas (isso evita erros se a tabela mudar no futuro).  
- Verifique se os dados correspondem ao **tipo de dado** da coluna.  
- Prefira `DEFAULT` em colunas automáticas (como `SERIAL`).  
- Use `INSERT ... SELECT` para cargas de dados maiores.  

---

📺 **Vídeo complementar:**  
[Aula 06 – Inserindo dados no SQL](https://www.youtube.com/watch?v=Hj2rkoiW8WY&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=9)

---

## ✔️ Confira a aula 6

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=6 n=junior
```

```text
Aula 6, Júnior  aulas/junior/aula-06.md

✅ clientes tem Maria Silva
✅ clientes tem João, Ana e Pedro
✅ clientes tem Lucas Rocha, com id automático
✅ clientes_backup tem só quem passa de 30 anos

Tudo certo. Marque a aula: make feito e=6 n=junior
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=6 n=junior
make status
```
