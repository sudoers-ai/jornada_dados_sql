Nesta aula:

* `UNION ALL` (com e sem duplicados)
* `INTERSECT` aplicado em tabelas diferentes
* `EXCEPT` para diferenciar conjuntos
* Combinações de operadores (`UNION` + `INTERSECT`)
* Ordem de precedência

---

# Aula 3 – SQL Intermediário (Operadores de Conjuntos)

Banco: **liga_sudoers**  
Tabelas: `pares`, `impares`, `notas`, `pessoas`, `salarios`

---

## 🔧 Comandos mostrados (comentados)

### 1) UNION vs UNION ALL
```sql
SELECT id FROM pares
UNION
SELECT id FROM impares;
-- Une os dois conjuntos SEM duplicados (o 0 está nas duas tabelas e aparece uma vez).

SELECT id FROM pares
UNION ALL
SELECT id FROM impares;
-- Une mantendo os duplicados (o 0 aparece duas vezes).
````

---

### 2) INTERSECT

```sql
SELECT cpf FROM pessoas
INTERSECT
SELECT cpf FROM salarios;
-- Lista apenas os CPFs presentes nas duas tabelas.
```

---

### 3) EXCEPT

```sql
SELECT cpf FROM pessoas
EXCEPT
SELECT cpf FROM salarios;
-- Mostra quem está em pessoas mas não está em salarios.
```

---

### 4) Combinação de operadores

```sql
SELECT id FROM pares
UNION
(SELECT id FROM impares
 INTERSECT
 SELECT tentativa1 FROM notas);
-- Primeiro calcula a interseção, depois une com pares.
```

---

### 5) Ordem de precedência

```sql
SELECT id FROM pares
UNION
SELECT id FROM impares
INTERSECT
SELECT tentativa1 FROM notas;
-- No PostgreSQL: INTERSECT é avaliado antes do UNION.
-- Equivalente a: pares ∪ (impares ∩ tentativa1 de notas)
```

---

## 🟡 Exercícios (múltipla escolha)

### 1) Diferença entre UNION e UNION ALL

Qual consulta mantém duplicados?

A)

```sql
SELECT id FROM pares
UNION
SELECT id FROM impares;
```

B)

```sql
SELECT id FROM pares
UNION ALL
SELECT id FROM impares;
```

C) Ambas mantêm duplicados.
D) Nenhuma mantém duplicados.

✅ **Resposta:** B

---

### 2) CPFs em comum

Com um operador de conjuntos, como listar os CPFs que estão em `pessoas` e também em `salarios`?

A)

```sql
SELECT cpf FROM pessoas
UNION SELECT cpf FROM salarios;
```

B)

```sql
SELECT cpf FROM pessoas
INTERSECT SELECT cpf FROM salarios;
```

C)

```sql
SELECT cpf FROM pessoas
EXCEPT SELECT cpf FROM salarios;
```

D)

```sql
SELECT cpf FROM pessoas
WHERE cpf IN (SELECT cpf FROM salarios);
```

✅ **Resposta:** B
(D acha os mesmos CPFs, mas não usa operador de conjuntos e repete o de Sidney, cadastrado duas vezes.)

---

### 3) Quem está só em `pessoas`

Como trazer os CPFs de `pessoas` que **não aparecem em `salarios`**?

A)

```sql
SELECT cpf FROM pessoas
EXCEPT SELECT cpf FROM salarios;
```

B)

```sql
SELECT cpf FROM pessoas
INTERSECT SELECT cpf FROM salarios;
```

C)

```sql
SELECT cpf FROM pessoas
UNION SELECT cpf FROM salarios;
```

D)

```sql
SELECT cpf FROM pessoas
MINUS SELECT cpf FROM salarios;
```

✅ **Resposta:** A

---

### 4) Ordem de avaliação

O que acontece em:

```sql
SELECT id FROM pares
UNION
SELECT id FROM impares
INTERSECT
SELECT tentativa1 FROM notas;
```

A) Avalia UNION primeiro, depois INTERSECT.
B) Avalia INTERSECT primeiro, depois UNION.
C) Avalia tudo ao mesmo tempo.
D) O PostgreSQL não permite essa query.

✅ **Resposta:** B

---

### 5) União e interseção combinadas

Qual consulta retorna todos os valores de `pares` e apenas os que estão **em comum** entre `impares` e `tentativa1` de `notas`?

A)

```sql
SELECT id FROM pares
UNION
(SELECT id FROM impares INTERSECT SELECT tentativa1 FROM notas);
```

B)

```sql
SELECT id FROM pares
INTERSECT
SELECT id FROM impares
UNION
SELECT tentativa1 FROM notas;
```

C)

```sql
SELECT id FROM pares
UNION ALL
SELECT id FROM impares
UNION ALL
SELECT tentativa1 FROM notas;
```

D)

```sql
SELECT id FROM pares, impares, notas;
```

✅ **Resposta:** A

---

## 💡 Dicas

* Use `UNION` quando quiser eliminar duplicados.
* Use `UNION ALL` quando duplicados importam (performance também é melhor).
* `INTERSECT` encontra o que é comum a dois conjuntos.
* `EXCEPT` encontra o que existe em um conjunto, mas não no outro.
* Lembre-se: no PostgreSQL, **INTERSECT tem precedência sobre UNION**.

---

## ✔️ Confira a aula 3

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=3 n=pleno
```

```text
Aula 3, Pleno  aulas/pleno/aula-03.md

✅ pares: 5 linhas, como vieram
✅ impares: 6 linhas, como vieram
✅ notas: 22 linhas, como vieram
✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=3 n=pleno
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=3 n=pleno
make status
```
