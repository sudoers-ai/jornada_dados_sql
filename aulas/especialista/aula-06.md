# Aula 06 - Inserção de Dados (INSERT) - Especialista

Já vimos como inserir dados em cenários básicos, intermediários e avançados.  
Agora, no nível **Especialista**, vamos explorar **estratégias de inserção em larga escala**, pensando em **alta performance, distribuição e arquiteturas de Big Data**.

---

## ⚡ Inserção paralela

Em tabelas muito grandes, um único `INSERT` pode se tornar gargalo.  
Alguns SGBDs e ferramentas permitem **inserções paralelas**:

- **PostgreSQL** → paralelismo pode ser alcançado via **particionamento** e múltiplos processos `COPY` em paralelo.  
- **Spark + JDBC** → escreve em paralelo em múltiplas partições.  

Exemplo com Spark:

```python
df.write \
  .format("jdbc") \
  .option("url", "jdbc:postgresql://localhost:5432/liga_sudoers") \
  .option("dbtable", "clientes") \
  .option("user", "sudoers") \
  .option("password", "password") \
  .mode("append") \
  .save()
```

👉 Aqui cada partição do DataFrame gera inserts em paralelo.  

---

## 🗂️ Inserção em tabelas particionadas

Quando lidamos com milhões/bilhões de registros, o ideal é **particionar** dados por chave lógica (ex: data).  

```sql
DROP TABLE IF EXISTS vendas_2025, vendas;

CREATE TABLE vendas (
    data_venda DATE,
    cliente_id INT,
    valor NUMERIC(10,2)
) PARTITION BY RANGE (data_venda);

CREATE TABLE vendas_2025 PARTITION OF vendas
FOR VALUES FROM ('2025-01-01') TO ('2026-01-01');
-- O limite final não entra: a partição vai até 31/12/2025.
```

> A tabela `vendas` **não vem com o banco**: ela é criada aqui, para você praticar sem
> mexer nas tabelas do curso. O `DROP TABLE` apaga a `vendas` de uma aula anterior, então
> dá para refazer este roteiro quantas vezes quiser. Se uma tabela ainda não existe, o
> `psql` avisa `table "vendas" does not exist, skipping`: é normal.

Depois, o `INSERT` é direcionado automaticamente para a partição correta:

```sql
INSERT INTO vendas (data_venda, cliente_id, valor)
VALUES ('2025-03-01', 101, 500.00);
```

Confira em que partição a linha ficou:

```sql
SELECT tableoid::regclass AS particao, * FROM vendas;
```

👉 Isso melhora performance de inserção e consultas.  

---

## 🏗️ Inserção em arquiteturas distribuídas

Em cenários de **Big Data**, o `INSERT` pode não ser a melhor opção.  
Usamos **frameworks distribuídos** e **data lakes** para ingestão massiva:

- **Hive / Spark SQL** → `INSERT INTO tabela SELECT ...`  
- **Delta Lake** → inserções otimizadas com ACID.  
- **Kafka Connect** → ingestão contínua em SGBDs.  

Exemplo Spark SQL em Delta Lake (só para ler: não roda no PostgreSQL):

```text
INSERT INTO delta.`/mnt/datalake/vendas`
SELECT * FROM staging_vendas WHERE ano = 2025;
```

---

## 🔄 Estratégias de ingestão

Existem diferentes estratégias para inserir dados em produção:

1. **Batch Ingestion (lotes)**  
   - Grandes volumes em horários definidos.  
   - Exemplo: carga diária com `COPY` ou Spark.

2. **Streaming Ingestion (tempo real)**  
   - Dados chegando continuamente.  
   - Exemplo: Kafka → Spark Structured Streaming → PostgreSQL.

3. **Micro-batching**  
   - Combina batch + streaming.  
   - Exemplo: processa dados a cada 1 minuto em mini-lotes.  

---

## 🎯 Tuning de performance em Inserts

- **Batch size** → evite inserir linha a linha, use lotes (`1000+` registros por vez).  
- **Checkpoint / commit interval** → em streaming, define a frequência de escrita.  
- **Write Ahead Logging (WAL)** → configure corretamente no PostgreSQL para balancear performance e durabilidade.  
- **Índices** → em cargas massivas, considere remover os índices antes e recriá-los após a inserção.  

---

## 🛡️ Alta disponibilidade

Em sistemas críticos, inserções precisam garantir **consistência e durabilidade**:

- **Replicação síncrona** → dados confirmados apenas após escrita em réplica.  
- **Sharding** → divide dados entre múltiplos nós para distribuir carga.  
- **Failover automático** → garante que inserts não parem em caso de queda do nó principal.  

---

## 📌 Exemplo de ingestão distribuída (Kafka → PostgreSQL)

```properties
# Configuração simplificada Kafka Connect
name=clientes-sink
connector.class=io.confluent.connect.jdbc.JdbcSinkConnector
tasks.max=4
connection.url=jdbc:postgresql://db:5432/liga_sudoers
connection.user=sudoers
connection.password=password
topics=clientes_topic
insert.mode=insert
batch.size=1000
```

👉 Aqui, dados chegam via **Kafka** e são gravados no PostgreSQL em paralelo com **4 tasks**.  

---

## ⚠️ Boas práticas de especialista

- Use **particionamento** para dados grandes.  
- Prefira **inserções em lote** ao invés de linha a linha.  
- Em pipelines críticos, implemente **idempotência** (evitar duplicatas).  
- Monitore métricas de ingestão (latência, throughput, locks).  
- Avalie se o banco relacional é a melhor escolha para o volume — em muitos casos, é melhor usar **Data Lake** + **ETL**.  

---

📺 **Vídeo complementar:**  
[Aula 06 – Inserindo dados no SQL](https://www.youtube.com/watch?v=Hj2rkoiW8WY&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=9)

---

## ✔️ Confira a aula 6

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=6 n=especialista
```

```text
Aula 6, Especialista  aulas/especialista/aula-06.md

✅ vendas é particionada e tem a partição vendas_2025
✅ a venda caiu na partição vendas_2025

Tudo certo. Marque a aula: make feito e=6 n=especialista
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=6 n=especialista
make status
```
