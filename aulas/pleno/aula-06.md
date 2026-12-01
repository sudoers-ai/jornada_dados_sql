# Aula 06 - Inserção de Dados (INSERT) - Intermediário

No nível iniciante vimos como inserir registros simples e múltiplos.  
Agora vamos evoluir para técnicas intermediárias que já são usadas no dia a dia de quem trabalha com **bancos de dados relacionais**.

---

## 🚀 Prepare a tabela

Crie a tabela `clientes`, com o valor padrão `TRUE` na coluna `ativo`:

```sql
DROP TABLE IF EXISTS clientes;

CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(100),
    idade INT,
    ativo BOOLEAN DEFAULT TRUE
);
```

> A tabela `clientes` **não vem com o banco**: ela é criada aqui, para você praticar
> sem mexer nas tabelas do curso. O `DROP TABLE` apaga a `clientes` de uma aula
> anterior, então dá para refazer este roteiro quantas vezes quiser. Na primeira vez
> o `psql` avisa `table "clientes" does not exist, skipping`: é normal.

---

## 🔄 Inserindo valores padrão

Às vezes queremos usar o valor **default** definido na criação da tabela.  

```sql
INSERT INTO clientes (nome, email, idade, ativo)
VALUES ('Carlos Silva', 'carlos@email.com', DEFAULT, DEFAULT);
```

👉 Aqui `ativo` assume o valor padrão definido na tabela (`TRUE`), e `idade`, que não tem padrão, fica `NULL`.  

---

## 📋 Inserindo apenas em algumas colunas

Não é obrigatório preencher todas as colunas, desde que as demais tenham valores `DEFAULT` ou permitam `NULL`:  

```sql
INSERT INTO clientes (nome, email)
VALUES ('Juliana Prado', 'juliana@email.com');
```

---

## 📊 Inserindo várias linhas de SELECT

O comando `INSERT ... SELECT` permite inserir dados de outra tabela.  

Primeiro, crie a tabela de destino:

```sql
DROP TABLE IF EXISTS clientes_backup;

CREATE TABLE clientes_backup (
    nome VARCHAR(100),
    email VARCHAR(100),
    idade INT
);
```

Agora copie:

```sql
INSERT INTO clientes_backup (nome, email, idade)
SELECT nome, email, idade
FROM clientes
WHERE ativo = TRUE;
```

👉 Muito usado em **cópias de segurança** ou migrações de dados. O `psql` responde
`INSERT 0 2`: os dois clientes estão ativos, pelo valor padrão.  

---

## 🧩 Inserindo com funções

É possível gerar valores dinamicamente no momento da inserção:  

```sql
INSERT INTO clientes (nome, email, idade, ativo)
VALUES (
  INITCAP('paulo almeida'),   -- primeira letra maiúscula
  LOWER('PAULO@EMAIL.COM'),  -- email em minúsculo
  EXTRACT(YEAR FROM AGE(DATE '1990-05-10')), -- idade calculada
  TRUE
);
```

---

## 🚀 Inserindo com conflito (UPSERT)

Em alguns SGBDs, como o PostgreSQL, é possível inserir e tratar duplicatas com `ON CONFLICT`:  

```sql
INSERT INTO clientes (id, nome, email, idade)
VALUES (1, 'Novo Nome', 'novo@email.com', 30)
ON CONFLICT (id)
DO UPDATE SET
  nome = EXCLUDED.nome,
  email = EXCLUDED.email,
  idade = EXCLUDED.idade;
```

👉 Se o `id = 1` já existir, em vez de erro, o registro será **atualizado**. Aqui ele existe: é o de Carlos Silva.  

---

## ⚠️ Boas práticas

- Prefira sempre explicitar as colunas do `INSERT`.  
- Use `DEFAULT` para colunas com auto incremento (`SERIAL`, `BIGSERIAL`).  
- Em cargas de dados grandes, prefira **`INSERT ... SELECT`** ao invés de vários `VALUES`.  
- Em integrações de sistemas, avalie o uso de **UPSERT** para evitar registros duplicados.  

---

📺 **Vídeo complementar:**  
[Aula 06 – Inserindo dados no SQL](https://www.youtube.com/watch?v=Hj2rkoiW8WY&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=9)

---

## ✔️ Confira a aula 6

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=6 n=pleno
```

```text
Aula 6, Pleno  aulas/pleno/aula-06.md

✅ Juliana entrou só com nome e email, e ficou ativa
✅ clientes_backup tem os clientes copiados
✅ Paulo entrou com nome e email ajustados por função
✅ o cliente 1 foi atualizado pelo UPSERT

Tudo certo. Marque a aula: make feito e=6 n=pleno
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=6 n=pleno
make status
```
