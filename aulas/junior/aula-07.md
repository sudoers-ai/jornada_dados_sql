# Aula 07 - Atualização de Dados (UPDATE) - Nível Iniciante

O comando `UPDATE` é utilizado para **alterar informações já existentes** em uma tabela.  
É um dos principais comandos do subconjunto **DML (Data Manipulation Language)**.

---

## 📝 Estrutura básica

```text
UPDATE nome_tabela
SET coluna1 = valor1, coluna2 = valor2, ...
WHERE condição;
```

📌 **Atenção:** se você não usar `WHERE`, **todos os registros da tabela serão atualizados**.

---

## 🚀 Exemplo prático

Crie a tabela `clientes`, já com três registros:

```sql
DROP TABLE IF EXISTS clientes;

CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(100),
    idade INT
);

INSERT INTO clientes (nome, email, idade)
VALUES
    ('Maria Silva', 'maria@email.com', 28),
    ('Ana Costa', 'ana@email.com', 25),
    ('João Souza', 'joao@email.com', 32);
```

> A tabela `clientes` **não vem com o banco**: ela é criada aqui, para você praticar
> sem mexer nas tabelas do curso. O `DROP TABLE` apaga a `clientes` de uma aula
> anterior, então dá para refazer este roteiro quantas vezes quiser. Na primeira vez
> o `psql` avisa `table "clientes" does not exist, skipping`: é normal.

### Atualizando a idade de um cliente:
```sql
UPDATE clientes
SET idade = 30
WHERE id = 1;
```

👉 Aqui apenas o cliente com `id = 1` terá a idade alterada para 30.

---

## 🔄 Atualizando uma única coluna

```sql
UPDATE clientes
SET nome = 'Maria Souza'
WHERE id = 2;
```

---

## 🧩 Atualizando múltiplas colunas

```sql
UPDATE clientes
SET nome = 'João Pedro',
    email = 'joao.pedro@email.com'
WHERE id = 3;
```

👉 Você pode alterar mais de um campo ao mesmo tempo.

Confira as três mudanças:

```sql
SELECT * FROM clientes ORDER BY id;
```

---

## ⚠️ Boas práticas para iniciantes

- Sempre utilize `WHERE` para evitar mudanças acidentais em todos os registros.  
- Antes de atualizar, rode um `SELECT` com a mesma condição para verificar quem será alterado.  
- Atualize registros de teste primeiro, depois aplique em produção.  

---

📺 **Vídeo complementar:**  
[Aula 07 – Atualizando dados no SQL](https://www.youtube.com/watch?v=u8C4WDZ1y5s&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=10) 

---

## ✔️ Confira a aula 7

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=7 n=junior
```

```text
Aula 7, Júnior  aulas/junior/aula-07.md

✅ o cliente 1, e só ele, está com 30 anos
✅ o cliente 2, e só ele, se chama Maria Souza
✅ o cliente 3 mudou de nome e de email

Tudo certo. Marque a aula: make feito e=7 n=junior
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=7 n=junior
make status
```
