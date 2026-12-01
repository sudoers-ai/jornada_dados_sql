No **Nível Sudoers 🛡️**, `WHERE` e `ORDER BY` deixam de ser apenas filtros e ordenadores, e passam a ser **pontos críticos de performance e arquitetura**.
Aqui o foco é: **tuning, segurança e otimização real em bases grandes**.

---

# Aula 5 – Nível Sudoers 🛡️ (WHERE e ORDER BY em Performance e Arquitetura)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `salarios`

---

## 🔧 Operadores e Estratégias Avançadas

### 1) Índices e WHERE seletivo
```sql
CREATE INDEX IF NOT EXISTS idx_pessoas_dt_nast ON pessoas (dt_nast);

EXPLAIN ANALYZE
SELECT * FROM pessoas WHERE dt_nast < '1950-01-01';
-- Numa tabela grande, o PostgreSQL usa o índice para filtrar mais rápido (Index Scan).
````

> `pessoas` tem 11 linhas: para tão pouco, o plano costuma mostrar `Seq Scan` (ler tudo),
> que sai mais barato do que passar pelo índice.

---

### 2) Índices compostos e ORDER BY

```sql
CREATE INDEX IF NOT EXISTS idx_salarios_depart_salario ON salarios (depart, salario DESC);

SELECT depart, salario FROM salarios
WHERE salario > 900
ORDER BY depart ASC, salario DESC;
-- Índice cobre filtro + ordenação: está na mesma ordem do ORDER BY.
```

---

### 3) Cuidado com funções no WHERE

❌ Lento:

```sql
SELECT * FROM pessoas
WHERE EXTRACT(YEAR FROM dt_nast) = 2000;
-- Quebra índice, força full scan.
```

✅ Melhor:

```sql
SELECT * FROM pessoas
WHERE dt_nast >= '2000-01-01'
  AND dt_nast < '2001-01-01';
-- Pode usar o índice de data.
```

---

### 4) ORDER BY em grandes volumes

```sql
SET work_mem = '64MB';

EXPLAIN ANALYZE
SELECT * FROM salarios ORDER BY salario DESC;
-- Ajustar work_mem ajuda a evitar "external sort" em disco.

RESET work_mem;
-- Volta ao padrão da sessão.
```

---

### 5) Parallel Query

```sql
EXPLAIN ANALYZE
SELECT * FROM salarios
WHERE salario > 1000
ORDER BY salario DESC;
-- Com tabelas grandes, PostgreSQL pode paralelizar o scan + sort.
```

---

### 6) Reescrevendo consultas pesadas

❌ Ruim:

```sql
SELECT * FROM pessoas
WHERE LOWER(nome) = 'sidney';
```

✅ Melhor (com índice funcional):

```sql
CREATE INDEX IF NOT EXISTS idx_pessoas_nome_lower ON pessoas (LOWER(nome));
SELECT * FROM pessoas WHERE LOWER(nome) = 'sidney';
-- Índice funcional suporta filtro case-insensitive.
```

---

## 🟣 Exercícios (múltipla escolha)

### 1) Índices e WHERE

Por que `EXTRACT(YEAR FROM dt_nast) = 2000` é ruim para performance?

A) Porque retorna resultado errado.
B) Porque não pode ser usado em WHERE.
C) Porque invalida o uso de índices.
D) Porque ORDER BY não funciona junto.

✅ **Resposta:** C

---

### 2) Índices compostos

Qual consulta pode se beneficiar de `CREATE INDEX idx_salarios_depart_salario ON salarios (depart, salario DESC)`?

A)

```sql
SELECT depart, salario FROM salarios
WHERE salario > 900 ORDER BY depart, salario DESC;
```

B)

```sql
SELECT cpf FROM salarios ORDER BY cpf;
```

C)

```sql
SELECT salario FROM salarios ORDER BY salario;
```

D)

```sql
SELECT * FROM salarios WHERE cpf > 10;
```

✅ **Resposta:** A

---

### 3) Funções no WHERE

Qual é a forma correta de buscar pessoas nascidas em 2000 usando índice?

A)

```sql
SELECT * FROM pessoas
WHERE EXTRACT(YEAR FROM dt_nast) = 2000;
```

B)

```sql
SELECT * FROM pessoas
WHERE dt_nast BETWEEN '2000-01-01' AND '2000-12-31';
```

C)

```sql
SELECT * FROM pessoas WHERE ano = 2000;
```

D)

```sql
SELECT * FROM pessoas WHERE dt_nast LIKE '2000%';
```

✅ **Resposta:** B

> *Nota:* A traz as mesmas pessoas, mas a função em volta da coluna impede o uso do
> índice em `dt_nast`.

---

### 4) work\_mem e ORDER BY

Por que aumentar `work_mem` pode acelerar queries com ORDER BY?

A) Porque força o uso de índice.
B) Porque permite que o sort ocorra em memória em vez de disco.
C) Porque cria índice temporário automaticamente.
D) Porque paraleliza todos os ORDER BY.

✅ **Resposta:** B

---

### 5) Parallel Query

O que o PostgreSQL pode fazer em queries grandes com WHERE + ORDER BY?

A) Dividir a execução em múltiplos processos (parallel query).
B) Sempre usar FULL SCAN sem índice.
C) Substituir ORDER BY por GROUP BY.
D) Criar índices automaticamente.

✅ **Resposta:** A

---

### 6) Índice funcional

Qual índice permite buscas case-insensitive em nomes?

A) `CREATE INDEX IF NOT EXISTS idx_pessoas_nome ON pessoas (nome);`
B) `CREATE INDEX IF NOT EXISTS idx_pessoas_nome_lower ON pessoas (LOWER(nome));`
C) `CREATE INDEX IF NOT EXISTS idx_pessoas_nome_ci ON pessoas (nome COLLATE "C");`
D) `CREATE INDEX IF NOT EXISTS idx_pessoas_nome_upper ON pessoas (UPPER(cpf));`

✅ **Resposta:** B

---

## 🛡️ Dicas de Guardião

* **Sempre evite funções diretas no WHERE** se quiser aproveitar índices.
* Índices compostos devem seguir a ordem dos filtros + ordenações mais usadas.
* Ajuste `work_mem` para operações com ORDER BY pesadas.
* Use índices funcionais para filtros case-insensitive ou calculados.
* Em bases grandes, pense em **parallel query** e **partitioning**.
* Como Guardião, sua missão é não só trazer resultados, mas trazer com **eficiência máxima**.

---

## ✔️ Confira a aula 5

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=5 n=sudoers
```

```text
Aula 5, Sudoers  aulas/sudoers/aula-05.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ o índice em pessoas(dt_nast) existe
✅ o índice composto em salarios existe
✅ o índice funcional em LOWER(nome) existe
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=5 n=sudoers
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=5 n=sudoers
make status
```
