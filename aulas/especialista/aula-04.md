# Aula 4 – SQL Especialista (Operadores em Estruturas Avançadas)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`, `notas`, `pares` e `pessoas_json` (criada nesta aula)

👉 Foco no Especialista: **recursos especializados do PostgreSQL** que combinam operadores com estruturas mais ricas.

* Operadores com **arrays** (`ANY`, `ALL`, `@>`, `<@`, `&&`)
* Operadores com **JSON/JSONB** (`->`, `->>`, `#>>`)
* **CASE aninhado** com múltiplas condições
* Uso de **COALESCE e NULLIF** em expressões
* Expressões condicionais dentro de CTEs

---

## 🔧 Comandos mostrados (comentados)

### 1) Operadores com arrays
```sql
SELECT cpf, nome
FROM pessoas
WHERE nome = ANY(ARRAY['Anne Frank','Edward VII','Sidney']);
-- Verifica se o nome está dentro de um array.
````

```sql
SELECT ARRAY[1,2,3] @> ARRAY[2];  -- true (contém 2)
SELECT ARRAY[1,2,3] && ARRAY[3,4]; -- true (interseção existe)
```

---

### 2) Operadores com JSON

Crie uma tabela com uma coluna JSONB:

```sql
DROP TABLE IF EXISTS pessoas_json;

CREATE TABLE pessoas_json (
    dados JSONB
);

INSERT INTO pessoas_json (dados)
VALUES
    ('{"cpf": "12345678900", "email": "adm@email.com", "endereco": {"cidade": "São Paulo", "cep": "01000-000"}}'),
    ('{"cpf": "32345678931", "email": "anne@email.com", "endereco": {"cidade": "Recife", "cep": "50000-000"}}');
```

> A tabela `pessoas_json` **não vem com o banco**: ela é criada aqui, para você praticar
> sem mexer nas tabelas do curso. O `DROP TABLE` apaga a que você criou antes, então dá
> para refazer este roteiro quantas vezes quiser. Na primeira vez o `psql` avisa
> `table "pessoas_json" does not exist, skipping`: é normal.

```sql
SELECT dados->>'cpf' AS cpf, dados->'endereco'->>'cidade' AS cidade
FROM pessoas_json;
-- Extrai campos de colunas JSON.
```

```sql
SELECT dados#>>'{endereco,cep}' AS cep
FROM pessoas_json;
-- Acessa aninhado via path.
```

---

### 3) CASE aninhado

```sql
SELECT nome,
       CASE 
         WHEN dt_nast IS NULL THEN 'Sem data'
         WHEN dt_nast >= '2000-01-01' THEN 
           CASE 
             WHEN nome LIKE 'T%' THEN 'Jovem T'
             ELSE 'Jovem'
           END
         WHEN dt_nast >= '1950-01-01' THEN 'Adulto'
         ELSE 'Sênior'
       END AS categoria
FROM pessoas;
-- CASE dentro de CASE.
```

---

### 4) COALESCE e NULLIF

```sql
SELECT nome, COALESCE(sexo,'Não informado') AS sexo
FROM pessoas;
-- Substitui NULL por valor padrão (veja Facebookson de Oliveira).

SELECT id, NULLIF(id,0) AS id_ajustado
FROM pares;
-- Retorna NULL se id for igual a 0.
```

---

### 5) Expressões condicionais em CTE

```sql
WITH medias AS (
  SELECT id, (tentativa1 + tentativa2) / 2.0 AS media FROM notas
)
SELECT id,
       CASE 
         WHEN media IS NULL THEN 'Falta nota'
         WHEN media >= 7 THEN 'Aprovado'
         ELSE 'Reprovado'
       END AS status
FROM medias;
-- Usa operadores e CASE em pipeline.
```

> Sem a linha do `IS NULL`, quem não tem uma das notas cairia no `ELSE` e sairia como
> reprovado.

---

## ⚫ Exercícios (múltipla escolha)

### 1) Operadores em arrays

Como verificar se `salario` é maior que todos os valores de um array?

A) `SELECT * FROM salarios WHERE salario > ALL(ARRAY[800,900,1000]);`
B) `SELECT * FROM salarios WHERE salario ANY(ARRAY[800,900,1000]);`
C) `SELECT * FROM salarios WHERE salario IN ALL(800,900,1000);`
D) `SELECT * FROM salarios WHERE salario ALL > ARRAY[800,900,1000];`

✅ **Resposta:** A

---

### 2) JSON

Qual consulta extrai, **como texto**, o campo `email` de uma coluna JSON chamada `dados`?

A) `SELECT dados.email FROM pessoas_json;`
B) `SELECT dados->'email' FROM pessoas_json;`
C) `SELECT dados->>'email' FROM pessoas_json;`
D) `SELECT email(dados) FROM pessoas_json;`

✅ **Resposta:** C

> *Nota:* B devolve o valor ainda como JSON, com as aspas.

---

### 3) CASE aninhado

Como classificar de forma especial os nascidos de 2000 em diante cujo nome começa com "T"?

A)

```sql
SELECT nome,
CASE WHEN dt_nast >= '2000-01-01'
     THEN CASE WHEN nome LIKE 'T%' THEN 'Jovem T'
               ELSE 'Jovem'
          END
     ELSE 'Outro'
END AS categoria
FROM pessoas;
```

B)

```sql
SELECT nome,
IF dt_nast >= '2000-01-01' AND nome LIKE 'T%' THEN 'Jovem T' ELSE 'Outro'
FROM pessoas;
```

C)

```sql
SELECT nome,
SWITCH(dt_nast, '2000-01-01','Jovem T') FROM pessoas;
```

D)

```sql
SELECT nome,
dt_nast >= '2000-01-01' ? 'Jovem' : 'Outro'
FROM pessoas;
```

✅ **Resposta:** A

---

### 4) COALESCE vs NULLIF

O que faz `NULLIF(x,0)`?

A) Retorna NULL sempre.
B) Retorna NULL se `x` for 0, caso contrário retorna `x`.
C) Substitui NULL por 0.
D) Retorna erro se `x` for NULL.

✅ **Resposta:** B

---

### 5) CTE com operadores

Qual consulta retorna status de aprovação corretamente?

A)

```sql
WITH medias AS (
  SELECT id, (tentativa1 + tentativa2) / 2.0 AS media FROM notas
)
SELECT id,
CASE WHEN media IS NULL THEN 'Falta nota'
     WHEN media >= 7 THEN 'Aprovado'
     ELSE 'Reprovado'
END
FROM medias;
```

B)

```sql
SELECT id, CASE media >= 7 'Aprovado' ELSE 'Reprovado'
FROM notas;
```

C)

```sql
WITH medias AS (
  SELECT id, media FROM notas
)
SELECT id, status FROM medias;
```

D)

```sql
SELECT id, CASE WHEN media THEN 'Aprovado' END FROM notas;
```

✅ **Resposta:** A

---

## 💡 Dicas

* Arrays em PostgreSQL têm operadores poderosos (`ANY`, `ALL`, `@>`, `<@`, `&&`).
* JSON/JSONB permite consultas sem normalizar tudo — mas exige cuidado com performance.
* `CASE` pode ser aninhado para regras complexas.
* `COALESCE` substitui valores nulos; `NULLIF` evita divisões por zero ou regras específicas.
* Combine operadores com CTEs para criar **pipelines claros e expressivos**.

---

## ✔️ Confira a aula 4

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=4 n=especialista
```

```text
Aula 4, Especialista  aulas/especialista/aula-04.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ notas: 22 linhas, como vieram
✅ pares: 5 linhas, como vieram
✅ pessoas_json tem 2 registros com endereço
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=4 n=especialista
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=4 n=especialista
make status
```
