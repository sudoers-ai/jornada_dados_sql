# Aula 07 - Atualização de Dados (UPDATE) - Nível Sudoers 🛡️

No nível **Sudoers**, o `UPDATE` deixa de ser apenas um comando de modificação de registros.  
Ele passa a ser uma ferramenta estratégica para **governança, auditoria, compliance, pipelines distribuídos e automação DataOps/MLOps**.

---

## 🔍 Auditoria e compliance

Cada atualização precisa ser rastreável para atender legislações como **LGPD** e **GDPR**.  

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
    coluna_modificada TEXT,
    valor_antigo TEXT,
    valor_novo TEXT,
    atualizado_em TIMESTAMP DEFAULT NOW()
);

CREATE OR REPLACE FUNCTION log_updates()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO clientes_audit (cliente_id, coluna_modificada, valor_antigo, valor_novo)
    VALUES (OLD.id, 'email', OLD.email, NEW.email);
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER audit_update
AFTER UPDATE OF email ON clientes
FOR EACH ROW
EXECUTE FUNCTION log_updates();
```

> As tabelas `clientes` e `clientes_audit` **não vêm com o banco**: elas são criadas aqui,
> para você praticar sem mexer nas tabelas do curso. O `DROP TABLE ... CASCADE` apaga as
> de uma aula anterior e o que dependia delas, então dá para refazer este roteiro quantas
> vezes quiser. Na primeira vez o `psql` avisa `table "clientes" does not exist, skipping`:
> é normal.

Troque um email e veja a auditoria:

```sql
UPDATE clientes
SET email = 'maria.silva@email.com'
WHERE id = 1;

SELECT cliente_id, coluna_modificada, valor_antigo, valor_novo FROM clientes_audit;
```

👉 Assim, toda alteração de email fica registrada automaticamente.

---

## 🌍 Atualizações em ambientes distribuídos

Em arquiteturas de **Big Data e Multicloud**, o `UPDATE` pode envolver múltiplos sistemas:  

- **Delta Lake** → `UPDATE` ACID em Data Lakehouse.  
- **BigQuery** → atualizações eficientes em tabelas particionadas.  
- **Sharding** → distribui updates em nós diferentes.  

Exemplo Delta Lake (outra ferramenta, só para ler: não roda no PostgreSQL do curso):

```text
UPDATE delta.`/mnt/datalake/clientes`
SET ativo = FALSE
WHERE ultima_compra < '2023-01-01';
```

---

## 🤖 DataOps e automação

No nível Sudoers, cada `UPDATE` faz parte de um pipeline automatizado:  

- **Airflow/Dagster/dbt** → orquestram atualizações em jobs versionados.  
- **CI/CD de dados** → scripts de `UPDATE` passam por versionamento e testes.  
- **Alertas em tempo real** → atualizações críticas disparam eventos em Grafana/Prometheus.  

Exemplo Airflow:

```python
update_task = PostgresOperator(
    task_id="desativar_clientes",
    postgres_conn_id="postgres_sudoers",
    sql="sql/update_desativar_clientes.sql"
)
```

---

## 🧬 MLOps e Feature Store

Atualizações também alimentam **pipelines de machine learning**:  

- **Atualização de features**: recalcular métricas usadas em modelos.  
- **Triggers inteligentes**: certos updates podem disparar re-treinos automáticos.  
- **Time Travel**: reproduzir versões anteriores dos dados para auditoria de modelos.  

Exemplo Delta Lake com Time Travel (só para ler):

```text
UPDATE features_churn
SET score_risco = novo_score
WHERE cliente_id = 123;
```

👉 O `UPDATE` cria uma nova versão da tabela; a anterior continua acessível com `VERSION AS OF`.

---

## 🛡️ Boas práticas Sudoers

- 🔑 **Auditabilidade** → todo update deve gerar histórico.  
- 🌐 **Multicloud ready** → updates desenhados para rodar em qualquer provedor.  
- 📊 **Idempotência** → updates reexecutáveis sem gerar inconsistência.  
- 🚨 **Monitoramento** → acompanhar locks, latência e impacto em pipelines.  
- 📑 **Governança de dados** → alinhar updates com catálogo e linhagem de dados.  

---

📺 **Vídeo complementar:**  
[Aula 07 – Atualizando dados no SQL](https://www.youtube.com/watch?v=u8C4WDZ1y5s&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=10) 

---

## ✔️ Confira a aula 7

No terminal (fora do `psql`), na pasta do repositório:

```bash
make conferir e=7 n=sudoers
```

```text
Aula 7, Sudoers  aulas/sudoers/aula-07.md

✅ só o email da cliente 1 mudou, e foi auditado

Tudo certo. Marque a aula: make feito e=7 n=sudoers
```

Cada ✅ é um resultado desta aula no banco. Um ❌ diz qual título deste roteiro resolve, e o `make` termina
com `make: *** Error 1`: é só o aviso de que falta algo. Confira **antes** de ir para outra aula
de 6 a 8, que recria as mesmas tabelas.

Tudo certo? Marque a aula e veja a próxima:

```bash
make feito e=7 n=sudoers
make status
```
