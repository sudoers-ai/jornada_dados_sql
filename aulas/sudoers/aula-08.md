# Aula 08 - Remoção de Dados (DELETE) - Nível Sudoers 🛡️

No nível **Sudoers**, o `DELETE` vai além de remover registros.  
Ele passa a ser parte de um **ecossistema de governança, auditoria, compliance e automação DataOps/MLOps**, garantindo que os dados sejam geridos com responsabilidade em ambientes críticos e distribuídos.

---

## 🔍 Auditoria e rastreabilidade

Cada remoção deve ser registrada para compliance (LGPD, GDPR, PCI-DSS).  

```sql
DROP TABLE IF EXISTS clientes, clientes_audit CASCADE;

CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(100),
    idade INT
);

INSERT INTO clientes (nome, email, idade)
VALUES
    ('Maria Silva', 'maria@email.com', 28),
    ('Ana Costa', 'ana@email.com', 25);

CREATE TABLE clientes_audit (
    id SERIAL,
    cliente_id INT,
    acao VARCHAR(10),
    removido_em TIMESTAMP DEFAULT NOW(),
    origem VARCHAR(50)
);

CREATE OR REPLACE FUNCTION log_deletes()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO clientes_audit (cliente_id, acao, origem)
    VALUES (OLD.id, 'DELETE', 'API-SUDOERS');
    RETURN OLD;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER audit_delete
AFTER DELETE ON clientes
FOR EACH ROW
EXECUTE FUNCTION log_deletes();
```

> As tabelas `clientes` e `clientes_audit` **não vêm com o banco**: elas são criadas aqui,
> para você praticar sem mexer nas tabelas do curso. O `DROP TABLE ... CASCADE` apaga as
> de uma aula anterior e o que dependia delas, então dá para refazer este roteiro quantas
> vezes quiser. Na primeira vez o `psql` avisa `table "clientes" does not exist, skipping`:
> é normal.

Remova um cliente e veja a auditoria:

```sql
DELETE FROM clientes
WHERE id = 1;

SELECT cliente_id, acao, origem FROM clientes_audit;
```

👉 Cada remoção agora é rastreada automaticamente.

---

## 🌍 Deletes em ambientes distribuídos

Em arquiteturas **Big Data** ou **Multicloud**, o `DELETE` precisa ser pensado em escala:  

- **Delta Lake** → garante consistência ACID mesmo em Data Lakehouse.  
- **BigQuery** → permite deletes eficientes em tabelas particionadas.  
- **Sharding** → distribui deletes entre múltiplos nós.  

Exemplo em Delta Lake (outra ferramenta, só para ler: não roda no PostgreSQL do curso):

```text
DELETE FROM delta.`/mnt/datalake/clientes`
WHERE ultima_compra < '2022-01-01';
```

---

## 🤖 DataOps e automação

No nível Sudoers, deletes fazem parte de pipelines automatizados:  

- **Orquestração** com Airflow/Dagster/dbt.  
- **CI/CD de dados**: scripts de delete versionados e revisados.  
- **Alertas**: remoções críticas geram eventos no Grafana/Prometheus.  

Exemplo com Airflow:

```python
delete_task = PostgresOperator(
    task_id="delete_inativos",
    postgres_conn_id="postgres_sudoers",
    sql="sql/delete_clientes_inativos.sql"
)
```

---

## 🧬 Deletes em MLOps

- **Feature Store** → remoções de features inválidas.  
- **Treinamento de modelos** → exclusão de dados corrompidos ou fora de compliance.  
- **Time Travel** → possibilita reverter deletes e restaurar datasets históricos.  

Exemplo em Delta Lake com Time Travel (só para ler):

```text
DELETE FROM features_churn
WHERE score_risco IS NULL;
```

👉 Depois, é possível consultar a versão anterior com `VERSION AS OF`.

---

## ⚔️ Boas práticas Sudoers

- Sempre **auditar** deletes em ambientes críticos.  
- Usar **linhagem de dados** para rastrear impacto.  
- Considerar **soft delete** em sistemas regulados (nunca perder histórico).  
- Avaliar impacto de remoções em **replicações e sincronizações multicloud**.  
- Integrar deletes a **estratégias de arquivamento** em Data Lake ou DW.  

---

📺 **Vídeo complementar:**  
[Aula 08 – Removendo dados no SQL](https://www.youtube.com/watch?v=qQ4PyIbYOnk&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=11) 

---

## ✔️ Confira a aula 8

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=8 n=sudoers
```

```text
Aula 8, Sudoers  aulas/sudoers/aula-08.md

✅ só a cliente 1 foi removida, e a remoção foi auditada

Tudo certo. Marque a aula: make feito e=8 n=sudoers
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=8 n=sudoers
make status
```
