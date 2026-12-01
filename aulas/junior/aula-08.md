# Aula 08 - Remoção de Dados (DELETE) - Nível Iniciante

O comando `DELETE` é utilizado para **remover registros de uma tabela**.  
Assim como o `UPDATE`, ele faz parte do subconjunto **DML (Data Manipulation Language)**.

---

## 📝 Estrutura básica

```text
DELETE FROM nome_tabela
WHERE condição;
```

📌 Sem o `WHERE`, **todos os registros da tabela serão apagados**.  
⚠️ Use sempre com cuidado.

---

## 🚀 Exemplo prático

Crie a tabela `clientes`, já com quatro registros:

```sql
DROP TABLE IF EXISTS clientes;

CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(100),
    idade INT,
    ativo BOOLEAN
);

INSERT INTO clientes (nome, email, idade, ativo)
VALUES
    ('Maria Silva', 'maria@email.com', 28, TRUE),
    ('Ana Costa', 'ana@email.com', 25, TRUE),
    ('João Souza', 'joao@email.com', 32, FALSE),
    ('Pedro Lima', 'pedro@email.com', 40, TRUE);
```

> A tabela `clientes` **não vem com o banco**: ela é criada aqui, para você praticar
> sem mexer nas tabelas do curso. O `DROP TABLE` apaga a `clientes` de uma aula
> anterior, então dá para refazer este roteiro quantas vezes quiser. Na primeira vez
> o `psql` avisa `table "clientes" does not exist, skipping`: é normal.

### Removendo um cliente específico
```sql
DELETE FROM clientes
WHERE id = 1;
```

👉 Remove apenas o cliente cujo `id` é igual a 1.

---

## 🔄 Removendo com base em condições

```sql
DELETE FROM clientes
WHERE ativo = FALSE;
```

👉 Remove todos os clientes que não estão mais ativos. O `psql` responde `DELETE 1`:
só João estava inativo. Confira quem ficou:

```sql
SELECT * FROM clientes ORDER BY id;
```

---

## ⚠️ Boas práticas para iniciantes

- Sempre use `WHERE` para evitar apagar todos os registros acidentalmente.  
- Teste sua condição primeiro com um `SELECT`:
  ```sql
  SELECT * FROM clientes WHERE idade > 30;
  ```
- Evite rodar `DELETE` direto em produção sem verificar antes.  
- Para ambientes críticos, prefira **inativar** registros com `UPDATE ativo = FALSE` ao invés de remover fisicamente.  

---

📺 **Vídeo complementar:**  
[Aula 08 – Removendo dados no SQL](https://www.youtube.com/watch?v=qQ4PyIbYOnk&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=11) 

---

## ✔️ Confira a aula 8

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=8 n=junior
```

```text
Aula 8, Júnior  aulas/junior/aula-08.md

✅ o cliente 1 foi removido, e só ele entre os ativos
✅ não sobrou cliente inativo

Tudo certo. Marque a aula: make feito e=8 n=junior
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=8 n=junior
make status
```
