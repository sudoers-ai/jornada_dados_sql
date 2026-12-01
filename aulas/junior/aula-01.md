# Aula 1 – SQL Iniciante (DDL da Jornada de Dados)

Banco: **liga_sudoers**  
Tabelas: `a`, `b`, `datas`, `impares`, `notas`, `pares`, `pessoas`, `pessoas2`, `salarios`

> Esta aula acompanha o vídeo da Jornada de Dados.  
> Objetivo: praticar SELECT, filtros básicos, ordenação, limites e valores únicos.

---

## 🔧 Comandos mostrados (comentados)

> Copie e cole no `psql`. Onde houver `<coluna>` substitua pelo nome real, se necessário.

### 1) Ver tudo de uma tabela
Mostra todas as colunas e linhas (útil para “enxergar” a tabela).

```sql
SELECT * FROM pessoas;
-- Dica: comece por SELECT * em qualquer tabela para entender a estrutura.
````

### 2) Selecionar colunas específicas

Traz apenas os campos que interessam (melhora leitura e performance).

```sql
SELECT nome, dt_nast FROM pessoas;
-- Mostra só nome e data de nascimento (evita ruído do SELECT *).
```

### 3) Filtrar linhas (WHERE)

Restringe o resultado a um conjunto que atende a uma condição.

```sql
SELECT * 
FROM pessoas 
WHERE dt_nast > '1950-01-01';
-- Só pessoas nascidas depois de 1º de janeiro de 1950.
```

> A data vai entre aspas simples, no formato `'ano-mês-dia'`. Quem está sem data
> (o campo aparece vazio: é o `NULL`) não entra no resultado.

### 4) Ordenar resultados (ORDER BY)

Controla a ordem da saída (ASC = crescente, DESC = decrescente).

```sql
SELECT * 
FROM salarios 
ORDER BY salario DESC;
-- Maiores salários primeiro.
```

### 5) Limitar quantidade (LIMIT)

Ótimo para amostras rápidas sem “inundar” a tela.

```sql
SELECT * 
FROM pares 
LIMIT 3;
-- A tabela tem 5 linhas; mostra apenas 3.
```

### 6) Valores distintos (DISTINCT)

Remove duplicatas na projeção selecionada.

```sql
SELECT DISTINCT depart 
FROM salarios;
-- São 9 salários, mas só 3 departamentos: cada um aparece uma vez.
```

### 7) Filtros por faixa (BETWEEN)

Filtra por intervalo inclusivo (extremos entram).

```sql
SELECT * 
FROM salarios 
WHERE salario BETWEEN 900 AND 1000;
-- Salários de 900 a 1000 (incluindo 900 e 1000).
```

### 8) Filtros por conjunto (IN)

Checa se o valor pertence a uma lista de opções.

```sql
SELECT * 
FROM pessoas 
WHERE nome IN ('Anne Frank','Edward VII','Sidney');
-- Somente os nomes indicados.
```

### 9) Filtros de texto (LIKE)

Busca por “padrões” (usa % como coringa).

```sql
SELECT * 
FROM pessoas 
WHERE nome LIKE 'A%';
-- Nomes que começam com 'A' (Administrador e Anne Frank).
```

### 10) Datas: truncar/ordenar (básico)

Exemplos simples para trabalhar com datas.

```sql
SELECT * 
FROM datas 
ORDER BY data DESC 
LIMIT 5;
-- Últimas 5 linhas pela coluna 'data' (mais recentes primeiro).
```

---

## 🟢 Exercícios (múltipla escolha)

Cada questão tem **1 alternativa correta**.
(Sugestão: rode os comandos e observe os resultados antes de marcar.)

### 1) Ver todas as pessoas

Qual comando retorna **todos os registros** da tabela `pessoas`?

A) `SELECT pessoas;`
B) `SELECT * FROM pessoas;`
C) `SHOW pessoas;`
D) `GET ALL FROM pessoas;`

✅ **Resposta:** B

---

### 2) Somente nome e data de nascimento

Como trazer apenas as colunas `nome` e `dt_nast` de `pessoas`?

A) `SELECT * FROM nome, dt_nast;`
B) `SELECT pessoas.nome, pessoas.dt_nast;`
C) `SELECT nome, dt_nast FROM pessoas;`
D) `SHOW nome, dt_nast FROM pessoas;`

✅ **Resposta:** C

> *Nota:* B está quase correta, mas sem o `FROM pessoas` a consulta não é válida.

---

### 3) Pessoas nascidas depois de 1990

Qual comando lista as pessoas **nascidas depois de 1º de janeiro de 1990**?

A) `SELECT * FROM pessoas HAVING dt_nast > '1990-01-01';`
B) `SELECT dt_nast > '1990-01-01' FROM pessoas;`
C) `SELECT * FROM pessoas WHERE dt_nast > '1990-01-01';`
D) `FILTER pessoas WHERE dt_nast > '1990-01-01';`

✅ **Resposta:** C

---

### 4) Ordenar salários do maior para o menor

Como retornar os salários em **ordem decrescente**?

A) `SELECT * FROM salarios ORDER BY salario DESC;`
B) `SELECT * FROM salarios ORDER BY salario ASC;`
C) `SELECT * FROM salarios GROUP BY salario DESC;`
D) `SELECT salario FROM salarios DESC;`

✅ **Resposta:** A

---

### 5) Trazer só 3 valores da tabela `pares`

Qual consulta devolve **apenas 3 linhas**?

A) `SELECT TOP 3 * FROM pares;`
B) `SELECT * FROM pares LIMIT 3;`
C) `SELECT * FROM pares WHERE ROWNUM <= 3;`
D) `SELECT * FROM pares SAMPLE 3;`

✅ **Resposta:** B

> *Nota:* `TOP` e `ROWNUM` não são do PostgreSQL.

---

### 6) Departamentos sem repetição

Como listar apenas os **valores distintos** da coluna `depart`, de `salarios`?

A) `SELECT depart FROM salarios;`
B) `SELECT UNIQUE depart FROM salarios;`
C) `SELECT DISTINCT depart FROM salarios;`
D) `SELECT depart FROM salarios ORDER BY DISTINCT depart;`

✅ **Resposta:** C

---

### 7) Filtrar faixa de salários (900 a 1.000)

Qual consulta usa **intervalo inclusivo**?

A) `SELECT * FROM salarios WHERE salario IN (900, 1000);`
B) `SELECT * FROM salarios WHERE salario BETWEEN 900 AND 1000;`
C) `SELECT * FROM salarios WHERE salario >= 900 OR salario <= 1000;`
D) `SELECT * FROM salarios WHERE salario > 900 AND salario < 1000;`

✅ **Resposta:** B

> *Nota:* `BETWEEN` inclui os extremos (900 e 1000). A alternativa D traz as mesmas
> linhas neste banco, porque ninguém ganha exatamente 900 ou 1000, mas ela **exclui**
> os extremos.

---

### 8) Nomes que começam com “A”

Qual consulta usa **LIKE** corretamente?

A) `SELECT * FROM pessoas WHERE nome LIKE '%A';`
B) `SELECT * FROM pessoas WHERE nome LIKE 'A%';`
C) `SELECT * FROM pessoas WHERE nome LIKE '%A%';`
D) `SELECT * FROM pessoas WHERE nome = 'A%';`

✅ **Resposta:** B

> *Dica:* `'A%'` = começa com A; `'%A'` = termina com A; `'%A%'` = contém A.

---

### 9) Ver as 5 datas mais recentes

Qual comando traz **as 5 últimas** linhas ordenadas pela coluna `data`?

A)

```sql
SELECT * FROM datas ORDER BY data ASC LIMIT 5;
```

B)

```sql
SELECT * FROM datas ORDER BY data DESC LIMIT 5;
```

C)

```sql
SELECT TOP 5 * FROM datas ORDER BY data DESC;
```

D)

```sql
SELECT * FROM datas WHERE data IN (5) ORDER BY data DESC;
```

✅ **Resposta:** B

---

## 💡 Dicas finais

* Prefira começar por `SELECT *` para reconhecer a estrutura e, depois, **selecione colunas específicas**.
* Use `ORDER BY` e `LIMIT` para inspecionar **amostras úteis**.
* Em filtros, confirme se o tipo da coluna bate com o valor filtrado (texto vs número vs data).

---

## ✅ Próximo passo

Quando finalizar o **iniciante**, vamos para o **intermediário**, ainda com base nas mesmas tabelas do seu DDL.

---

## ✔️ Confira a aula 1

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=1 n=junior
```

```text
Aula 1, Júnior  aulas/junior/aula-01.md

✅ pessoas: 11 linhas, como vieram
✅ salarios: 9 linhas, como vieram
✅ pares: 5 linhas, como vieram
✅ datas: 3 linhas, como vieram
⚠️  esta aula é só de consultas: não deixa nada no banco para conferir. Compare os seus resultados com os comentários do roteiro.
⚠️  respondeu aos exercícios do fim do roteiro antes de olhar a resposta?

Tudo certo. Marque a aula: make feito e=1 n=junior
```

Esta aula só consulta: não há o que conferir no banco além das tabelas que ela usa. Os ⚠️ são lembretes.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=1 n=junior
make status
```
