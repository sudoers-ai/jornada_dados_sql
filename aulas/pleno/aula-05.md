Nesta aula:

* **Operadores de comparação** (`BETWEEN`, `IN`, `IS NULL`, `IS NOT NULL`)
* **Ordenações múltiplas** (`ORDER BY coluna1, coluna2`)
* **Aliases em ORDER BY** (ordenar por colunas derivadas)
* **Expressões condicionais no WHERE** (com `CASE`)
* Diferença prática entre `NULL` e valores explícitos.

---

# Aula 5 – SQL Intermediário (WHERE e ORDER BY na prática)

Banco: **liga_sudoers**  
Tabelas: `pessoas`, `notas`

---

## 🔧 Comandos mostrados (comentados)

### 1) Comparações avançadas
```sql
SELECT * FROM pessoas
WHERE dt_nast BETWEEN '1980-01-01' AND '2000-12-31';
-- Nascidos entre 01/01/1980 e 31/12/2000, inclusive.
````

```sql
SELECT * FROM pessoas
WHERE nome IN ('Anne Frank','Edward VII','Sidney');
-- Verifica se o valor está em uma lista.
```

---

### 2) Trabalhando com NULL

```sql
SELECT * FROM pessoas
WHERE dt_nast IS NULL;
-- Filtra registros sem data de nascimento.
```

```sql
SELECT * FROM pessoas
WHERE dt_nast IS NOT NULL;
-- Filtra registros com data de nascimento informada.
```

---

### 3) Múltiplas ordenações

```sql
SELECT nome, dt_nast FROM pessoas
ORDER BY dt_nast ASC, nome ASC;
-- Ordena primeiro pela data (mais antiga → mais recente: do mais velho ao mais novo),
-- e em caso de empate, pelo nome (A → Z).
-- Quem está sem data (NULL) fica no fim, em ordem de nome.
```

---

### 4) ORDER BY usando alias

```sql
SELECT cpf, (tentativa1 + tentativa2) / 2.0 AS media
FROM notas
ORDER BY media DESC;
-- Ordena por uma coluna derivada.
-- No DESC, as médias vazias (NULL: falta uma das notas) aparecem primeiro.
```

---

### 5) WHERE com CASE

```sql
SELECT * FROM pessoas
WHERE CASE 
        WHEN dt_nast IS NULL THEN 'Sem data'
        WHEN EXTRACT(YEAR FROM AGE(dt_nast)) < 18 THEN 'Menor'
        ELSE 'Maior'
      END = 'Maior';
-- Filtra somente os maiores de idade.
-- Sem o primeiro WHEN, quem não tem data cairia no ELSE e entraria como 'Maior'.
```

---

## 🟡 Exercícios (múltipla escolha)

### 1) BETWEEN

Qual consulta retorna pessoas nascidas de 1980 a 2000?

A)

```sql
SELECT * FROM pessoas WHERE dt_nast >= '1980-01-01' AND dt_nast <= '2000-12-31';
```

B)

```sql
SELECT * FROM pessoas WHERE dt_nast BETWEEN '1980-01-01' AND '2000-12-31';
```

C) Ambas A e B.
D) Nenhuma das duas.

✅ **Resposta:** C

---

### 2) IN

Como retornar apenas pessoas chamadas Anne Frank, Edward VII ou Sidney?

A)

```sql
SELECT * FROM pessoas WHERE nome IN ('Anne Frank','Edward VII','Sidney');
```

B)

```sql
SELECT * FROM pessoas WHERE nome = 'Anne Frank' OR 'Edward VII' OR 'Sidney';
```

C)

```sql
SELECT * FROM pessoas WHERE nome LIKE 'Anne Frank|Edward VII|Sidney';
```

D)

```sql
SELECT * FROM pessoas WHERE nome HAS ('Anne Frank','Edward VII','Sidney');
```

✅ **Resposta:** A

---

### 3) NULL

Qual consulta lista pessoas sem data de nascimento?

A)

```sql
SELECT * FROM pessoas WHERE dt_nast = NULL;
```

B)

```sql
SELECT * FROM pessoas WHERE dt_nast IS NULL;
```

C)

```sql
SELECT * FROM pessoas WHERE dt_nast == NULL;
```

D)

```sql
SELECT * FROM pessoas WHERE dt_nast LIKE NULL;
```

✅ **Resposta:** B

---

### 4) Múltiplas ordenações

Como ordenar do mais velho para o mais novo, e em caso de empate pelo nome?

A)

```sql
SELECT nome, dt_nast FROM pessoas ORDER BY dt_nast ASC, nome ASC;
```

B)

```sql
SELECT nome, dt_nast FROM pessoas ORDER BY dt_nast DESC, nome ASC;
```

C)

```sql
SELECT nome, dt_nast FROM pessoas ORDER BY nome, dt_nast;
```

D)

```sql
SELECT nome, dt_nast FROM pessoas SORT BY dt_nast ASC, nome ASC;
```

✅ **Resposta:** A

---

### 5) ORDER BY alias

Como ordenar alunos pela média de notas, da maior para a menor?

A)

```sql
SELECT cpf, (tentativa1 + tentativa2) / 2.0 AS media FROM notas ORDER BY media DESC;
```

B)

```sql
SELECT cpf, (tentativa1 + tentativa2) / 2.0 AS media FROM notas ORDER BY (tentativa1 + tentativa2) / 2.0 DESC;
```

C) Ambas A e B funcionam.
D) Nenhuma das duas.

✅ **Resposta:** C

---

## 💡 Dicas

* `BETWEEN` é inclusivo: inclui os extremos.
* `IN` é mais limpo do que encadear vários `OR`.
* Nunca use `= NULL` → sempre `IS NULL` / `IS NOT NULL`.
* Ordenar por múltiplas colunas ajuda em relatórios consistentes.
* Ordenar por **alias** deixa queries mais legíveis.

---

## ✔️ Confira a aula 5

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=5 n=pleno
```

```text
Aula 5, Pleno  aulas/pleno/aula-05.md

✅ pessoas: 11 linhas, como vieram
✅ notas: 22 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=5 n=pleno
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=5 n=pleno
make status
```
