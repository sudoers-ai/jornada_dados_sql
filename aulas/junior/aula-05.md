# Aula 5 – SQL Iniciante (WHERE e ORDER BY)

Banco: **liga_sudoers**  
Tabelas usadas: `pessoas`, `salarios`, `notas`, `datas`

---

##  Comandos mostrados (comentados)

### 1) WHERE – filtrar linhas
```sql
SELECT * FROM pessoas
WHERE dt_nast < '1990-01-01';
-- Traz apenas pessoas nascidas antes de 1990.
````

---

### 2) WHERE com texto

```sql
SELECT * FROM pessoas
WHERE nome LIKE 'A%';
-- Traz pessoas cujo nome começa com 'A'.
```

---

### 3) Combinação de condições (AND / OR)

```sql
SELECT * FROM pessoas
WHERE dt_nast >= '2000-01-01' AND nome LIKE 'J%';
-- Nascidos de 2000 em diante cujo nome começa com 'J'.
```

```sql
SELECT * FROM notas
WHERE tentativa1 >= 7 OR tentativa2 >= 7;
-- Quem tirou 7 ou mais em pelo menos uma das tentativas.
```

---

### 4) ORDER BY – ordenar resultados

```sql
SELECT nome, dt_nast FROM pessoas
ORDER BY dt_nast DESC;
-- Da data mais recente para a mais antiga: do mais jovem para o mais velho.
-- No DESC, quem está sem data (NULL) aparece primeiro.
```

---

### 5) Combinar WHERE + ORDER BY + LIMIT

```sql
SELECT cpf, salario FROM salarios
WHERE salario > 1000
ORDER BY salario ASC
LIMIT 3;
-- Os 3 menores salários acima de 1000, do menor para o maior.
```

---

## Exercícios (múltipla escolha)

### 1) Filtrar por data de nascimento

Como trazer apenas pessoas nascidas depois de 1º de janeiro de 1990?

A)

```sql
SELECT * FROM pessoas WHERE dt_nast > '1990-01-01';
```

B)

```sql
SELECT * FROM pessoas HAVING dt_nast > '1990-01-01';
```

C)

```sql
SELECT * FROM pessoas FILTER dt_nast > '1990-01-01';
```

D)

```sql
SELECT dt_nast FROM pessoas WHERE dt_nast = '1990-01-01';
```

✅ **Resposta:** A

---

### 2) Filtrar por texto

Como retornar nomes que terminam com "o"?

A)

```sql
SELECT * FROM pessoas WHERE nome LIKE '%o';
```

B)

```sql
SELECT * FROM pessoas WHERE nome LIKE 'o%';
```

C)

```sql
SELECT * FROM pessoas WHERE nome = '%o';
```

D)

```sql
SELECT * FROM pessoas WHERE nome ~ '^o';
```

✅ **Resposta:** A

---

### 3) AND vs OR

Quais pessoas nasceram de 2000 em diante **ou** têm o nome começando com "E"?

A)

```sql
SELECT * FROM pessoas WHERE dt_nast >= '2000-01-01' OR nome LIKE 'E%';
```

B)

```sql
SELECT * FROM pessoas WHERE dt_nast >= '2000-01-01' AND nome LIKE 'E%';
```

C)

```sql
SELECT * FROM pessoas WHERE NOT dt_nast < '2000-01-01';
```

D)

```sql
SELECT * FROM pessoas WHERE nome LIKE 'E%' AND dt_nast < '2000-01-01';
```

✅ **Resposta:** A

---

### 4) Ordenação crescente

Como ordenar pessoas da data de nascimento mais antiga para a mais recente?

A)

```sql
SELECT nome, dt_nast FROM pessoas ORDER BY dt_nast ASC;
```

B)

```sql
SELECT nome, dt_nast FROM pessoas ORDER BY dt_nast DESC;
```

C)

```sql
SELECT nome, dt_nast FROM pessoas ORDER BY dt_nast;
```

D)

```sql
SELECT nome, dt_nast FROM pessoas ORDER BY ABS(dt_nast);
```

✅ **Resposta:** A e C (ASC é padrão)

---

### 5) Filtrar salários e limitar

Mostrar os **3 salários mais altos** dentre os que são maiores que 1000:

A)

```sql
SELECT cpf, salario FROM salarios
WHERE salario > 1000
ORDER BY salario DESC
LIMIT 3;
```

B)

```sql
SELECT cpf, salario FROM salarios
WHERE salario > 1000
ORDER BY salario ASC
LIMIT 3;
```

C)

```sql
SELECT * FROM salarios LIMIT 3 WHERE salario > 1000 ORDER BY salario DESC;
```

D)

```sql
SELECT cpf, salario FROM salarios
ORDER BY salario DESC
WHERE salario > 1000
LIMIT 3;
```

✅ **Resposta:** A

---

## Dicas rápidas

* Use `WHERE` para filtrar linhas antes de qualquer ordenação.
* `AND` e `OR` combinam várias condições (use parênteses se tiver mais de uma mistura).
* `LIKE 'A%'` busca prefixo; `'%A%'` busca substring.
* `ORDER BY` define como os resultados aparecem; `ASC` é padrão, `DESC` inverte.
* `LIMIT` é útil para mostrar amostras (ex.: as 5 primeiras linhas).

---

## ✔️ Confira a aula 5

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=5 n=junior
```

```text
Aula 5, Júnior  aulas/junior/aula-05.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ notas: 22 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=5 n=junior
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=5 n=junior
make status
```
