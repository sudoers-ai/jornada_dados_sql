# Jornada Engenharia de Dados
Bem-vindo ao **Mapa do Engenheiro de Dados**, um programa prático e desafiador que recria situações reais enfrentadas por profissionais da área de dados.  
Neste módulo, você será guiado no aprendizado do **SQL**.

Ao longo do curso, você aprenderá os fundamentos e aplicará técnicas avançadas da linguagem, desenvolvendo consultas transacionais e analíticas até alcançar um nível de maestria.

> 👉 **Por onde começar:** suba o banco em [Como começar](#como-comecar) e siga a
> [sequência das aulas](#sequencia-das-aulas): cada aula tem um vídeo e um roteiro
> em cinco níveis, do Júnior ao Sudoers. A teoria logo abaixo é para consulta.

---

## 🗂️ Sobre o ANSI-SQL
O **ANSI-SQL** é o padrão definido para a **Structured Query Language (SQL)**, a linguagem declarativa utilizada nos principais **Sistemas Gerenciadores de Banco de Dados Relacionais (SGBDs)**.  

Embora o SQL tenha sido inicialmente criado pela IBM, rapidamente surgiram diversos “dialetos” desenvolvidos por outros fabricantes. Para garantir compatibilidade e consistência, o **American National Standards Institute (ANSI)** e a **ISO** definiram um padrão oficial para a linguagem.

As versões mais importantes incluem:
- **SQL-92 (1992)**: consolidou a padronização inicial.  
- **SQL:1999 (SQL3)**: introduziu queries recursivas, triggers, expressões regulares de emparelhamento e recursos de orientação a objetos.  
- **SQL:2003**: adicionou suporte ao XML, sequências padronizadas e colunas de auto-incremento (identity).  

Apesar da padronização, cada fornecedor ainda adiciona extensões próprias. Em geral, a linguagem pode ser migrada entre plataformas com poucas mudanças estruturais.

---

## 🔹 Subconjuntos da SQL

A linguagem SQL é dividida em **subconjuntos**, de acordo com as operações que queremos efetuar sobre um banco de dados.  

### 📊 Tabela comparativa

| Subconjunto | Nome completo | Finalidade | Principais comandos |
|-------------|---------------|------------|---------------------|
| **DDL** | Data Definition Language | Define e altera estruturas do banco de dados (tabelas, índices, etc.) | `CREATE`, `DROP`, `ALTER` |
| **DML** | Data Manipulation Language | Manipula registros dentro das tabelas | `INSERT`, `UPDATE`, `DELETE`, `SELECT INTO` |
| **DCL** | Data Control Language | Gerencia permissões e segurança de acesso | `GRANT`, `REVOKE` |
| **DTL** | Data Transaction Language | Controla transações (início, confirmação e desfazer) | `BEGIN WORK`/`START TRANSACTION`, `COMMIT`, `ROLLBACK` |
| **DQL** | Data Query Language | Consulta e recuperação de dados | `SELECT` |

> 📌 O comando **SELECT** é tecnicamente classificado como **DQL**, mas também é considerado parte essencial do **DML** por muitos fabricantes.


## 🧮 Operadores em SQL

Dentro dos **SGBDs**, existe um grande conjunto de **operadores embutidos**, que permitem realizar cálculos, manipulação de texto, comparações e operações lógicas diretamente nas queries.

## 🧮 Operadores em SQL

Dentro dos **SGBDs**, existe um grande conjunto de **operadores embutidos**, que permitem realizar cálculos, manipulação de texto, comparações e operações lógicas diretamente nas queries.

### 🔢 Operadores Numéricos
- `+` → Soma  
- `-` → Subtração  
- `*` → Multiplicação  
- `/` → Divisão  
- `%` → Resto da divisão  
- `^` → Exponencial  
- `|/` → Raiz quadrada  
- `||/` → Raiz cúbica  
- `!` → Fatorial  

### 🔐 Operadores Lógicos
- `AND` → Retorna verdadeiro se ambas as condições forem verdadeiras.  
- `OR` → Retorna verdadeiro se pelo menos uma condição for verdadeira.  
- `NOT` → Inverte o resultado lógico.  

### ⚡ Operadores Binários
- `&` → Executa um **AND** a nível de bit.  
- `|` → Executa um **OR** a nível de bit.  
- `<<` → Desloca bits para a esquerda.  
- `>>` → Desloca bits para a direita.  

### 📏 Operadores Relacionais
- `<` → Menor que  
- `>` → Maior que  
- `!=` ou `<>` → Diferente de  
- `=` → Igual  
- `>=` → Maior ou igual a  
- `<=` → Menor ou igual a  

### 🔤 Operadores de String
- `||` → Concatenação de strings (PostgreSQL).  
- `CONCAT(str1, str2)` → Concatenação de strings (MySQL).  
- `LIKE` → Busca padrões dentro de uma string.  
- `SIMILAR TO` → Busca padrões com expressões regulares.  

> 🎯 **Dica prática:** operadores são a base de consultas inteligentes. Dominar seu uso garante filtros mais precisos e análises mais poderosas.

---

## 🗃️ Tipos de Dados em SQL

O **ANSI-SQL** define um conjunto de tipos de dados fundamentais, utilizados em quase todos os SGBDs. Cada tipo foi projetado para armazenar informações específicas, garantindo consistência e eficiência nas consultas.

### 🔢 Tipos Numéricos

**Inteiros**  
- `SMALLINT`, `INTEGER`, `BIGINT`: armazenam números inteiros, sem parte fracionária.  
  - `INTEGER` é o mais usado por equilibrar desempenho e espaço.  
  - `SMALLINT` só é útil em cenários com recursos de disco muito limitados.  
  - `BIGINT` deve ser usado apenas quando `INTEGER` não for suficiente.  

**Precisão Arbitrária**  
- `NUMERIC(p, s)` e `DECIMAL(p, s)`: permitem até 1.000 dígitos com precisão exata.  
  - `p` = precisão total.  
  - `s` = escala (quantidade de casas decimais).  
  - Exemplo: `NUMERIC(5,2)` armazena valores até **999,99**.  
  - Ideal para valores monetários.  

**Ponto Flutuante**  
- `REAL`, `FLOAT`, `DOUBLE PRECISION`: tipos não exatos (IEEE 754).  
  - `REAL` → ~6 dígitos de precisão.  
  - `DOUBLE PRECISION` → ~15 dígitos de precisão.  
  - Possuem valores especiais: `Infinity`, `-Infinity`, `NaN`.  
  - ⚠️ Não devem ser usados para cálculos financeiros.  

**Auto-incremento (sequenciais)**  
- `SERIAL`, `BIGSERIAL`: criam colunas com valores únicos automaticamente (similar ao `AUTO_INCREMENT`).  
  - Muito usado para chaves primárias.  

---

### 🔤 Tipos de Caracteres

- `CHAR(n)` → comprimento fixo, preenchido com espaços.  
- `VARCHAR(n)` → comprimento variável com limite.  
- `TEXT` → comprimento variável ilimitado.  

> 📌 Observação: `CHAR` geralmente é pouco usado. `VARCHAR` e `TEXT` são preferidos na prática.

---

### ✅ Tipo Lógico

- `BOOLEAN` → valores `TRUE`, `FALSE` ou `NULL` (desconhecido).  

---

### 🕒 Tipos de Data e Hora

- `DATE` → somente data (AAAA-MM-DD).  
- `TIME[(p)] [WITHOUT TIME ZONE]` → hora.  
- `TIME[(p)] WITH TIME ZONE` → hora com fuso horário.  
- `TIMESTAMP[(p)] [WITHOUT TIME ZONE]` → data e hora.  
- `TIMESTAMP[(p)] WITH TIME ZONE` → data e hora com fuso horário.  
- `INTERVAL [(p)]` → intervalo de tempo.  

Exemplo:
```sql
SELECT CURRENT_DATE, CURRENT_TIME, NOW();
```

---

### 🌍 Outros Tipos de Dados

Além dos básicos, muitos SGBDs adicionam tipos extras:  
- **JSON** → armazenamento de dados em formato JSON válido.  
- **GEOMETRIC** → pontos, linhas, polígonos.  
- **TEXT SEARCH** → tipos especiais para busca textual (`tsvector`, `tsquery`).  
- **XML** → dados estruturados em XML.  

---

# Liga Sudoers - Treinamento SQL

Este repositório fornece uma estrutura prática para aprendizado de SQL, incluindo:  
- 1 ambiente PostgreSQL pré-configurado  

📺 Cada aula tem vídeo e roteiro em cinco níveis: veja a [sequência das aulas](#sequencia-das-aulas).

---

## 👤 Perfil e Responsabilidades

Perfis de profissionais e suas responsabilidades no dia a dia dos processos mostrados:

### Data Analyst ou Business Intelligence (BI) Analyst
**Responsabilidades:**
- Criar visualizações e relatórios interativos para tomada de decisão.  
- Utilizar ferramentas de BI como Power BI, Tableau, Looker ou Metabase.  
- Definir métricas e KPIs com base nos requisitos de negócios.  
- Trabalhar com stakeholders para transformar dados em insights acionáveis.  

---

## 🎯 Objetivo
Em poucos passos, você terá o banco **PostgreSQL** rodando localmente com tabelas e dados de exemplo prontos para praticar.  
👉 Não é necessário instalar PostgreSQL diretamente nem configurar manualmente.

---

## 📦 Pré-requisitos
- [Docker Desktop](https://www.docker.com/products/docker-desktop) (Windows/Mac) ou Docker Engine (Linux)  
- Docker Compose (já incluso no Docker Desktop)  
- `make` e `git` (no Windows, siga [Preparando o Windows](./docs/windows.md) e use sempre o terminal do **Ubuntu**)  
- ~2 GB livres em disco  

---

<a id="como-comecar"></a>
## 🚀 Como começar

Digite uma linha de cada vez:

```bash
# 1. Clone este repositório
mkdir -p ~/jornada
cd ~/jornada
git clone https://github.com/sudoers-ai/jornada_dados_sql
cd jornada_dados_sql

# 2. Confira o Docker, a porta e a memória
make verificar

# 3. Suba o banco (na 1ª vez ele cria as tabelas e os dados)
make subir

# 4. Confira se está tudo certo
make conferir e=0

# 5. Pare o container quando não quiser mais usar (os dados ficam guardados)
make derruba
```

É a mesma pasta do botão **Instalar**, então a Jornada reconhece a cópia. Se ela já estiver aberta, recarregue a página.

Sem `make`? Veja o comando equivalente de cada um em [Comandos](./docs/comandos.md).

| Documento | Para quê |
|---|---|
| [Checklist](./docs/checklist.md) | o que fazer antes, durante e depois de cada aula |
| [FAQ](./docs/faq.md) | erros comuns e soluções |
| [Comandos](./docs/comandos.md) | todos os atalhos e os comandos por trás deles |
| [Preparando o Windows](./docs/windows.md) | WSL2, Docker Desktop e `make` |

<a id="ja-usava"></a>
### 🔁 Já usava este repositório?

A versão do PostgreSQL agora é fixa (16). Antes o repositório pegava sempre a
mais nova, e as versões 18 em diante não sobem com a configuração deste banco.

**Nunca subiu o banco, ou ele parou de subir com `in 18+, these Docker images`?**
Não precisa fazer nada além do passo 3 acima.

**Já tinha o banco no ar?** O `make subir` recria o container com a configuração nova e
**mantém os seus dados**.

**Depois de atualizar, o container não sobe?** Veja o motivo:

```bash
make logs
```

Se aparecer algo como:

```
FATAL:  database files are incompatible with server
DETAIL:  The data directory was initialized by PostgreSQL version 17, which is not compatible with this version 16.16
```

o seu banco foi criado por outra versão (no exemplo, a 17). **Os dados estão
guardados.** Escreva essa versão no arquivo `.env` e suba de novo:

```bash
printf '\nVERSAO_POSTGRES=17\n' >> .env
make subir
```

> Prefere recomeçar com o banco novo? `make limpar` **apaga o banco** e tudo que você
> criou nele; o `make subir` seguinte cria outro, com as tabelas do curso.

Já baixou em outra pasta e ainda não clicou em **Instalar**? No terminal, crie a pasta com `mkdir -p ~/jornada`, mova o curso com `mv ~/jornada_dados_sql ~/jornada/` (se você baixou em outro lugar, troque `~/jornada_dados_sql` por ele) e recarregue a página. Se já clicou, peça ajuda na Recepção da Liga antes de mover.

---

## 🛠️ Acessar PostgreSQL

```bash
make psql
```

O prompt muda para `liga_sudoers=#`. Para sair, `\q`.

🔑 Para outro programa (DBeaver, pgAdmin...): servidor `localhost`, porta `5434`, banco
`liga_sudoers`, usuário `sudoers`, senha `password`.

---

## 🧭 Onde eu parei? Fiz certo?

Três comandos acompanham você pelo curso. Rode no terminal, **fora** do `psql`:

```bash
make status                  # onde eu parei?  o banco, as aulas feitas e a próxima
make conferir e=6 n=junior   # fiz certo?      uma aula (aqui, a 6 do Júnior), item por item
make feito e=6 n=junior      # terminei        marca a aula
```

`e` é a aula (1 a 8) e `n`, o nível: `junior`, `pleno`, `senior`, `especialista` ou
`sudoers`. Sem o `n`, vale o Júnior.

### `make status` — onde eu parei?

É o comando do começo de cada sessão. Este é o de quem marcou as três primeiras aulas:

```text
banco    ● pronto
tabelas  ✅ as 9 tabelas do curso estão como vieram

aulas feitas      1  2  3  4  5  6  7  8
  Júnior        ✅ ✅ ✅ ⬜ ⬜ ⬜ ⬜ ⬜
  Pleno         ⬜ ⬜ ⬜ ⬜ ⬜ ⬜ ⬜ ⬜
  Sênior        ⬜ ⬜ ⬜ ⬜ ⬜ ⬜ ⬜ ⬜
  Especialista  ⬜ ⬜ ⬜ ⬜ ⬜ ⬜ ⬜ ⬜
  Sudoers       ⬜ ⬜ ⬜ ⬜ ⬜ ⬜ ⬜ ⬜

➡️  próxima: aula 4, Júnior: aulas/junior/aula-04.md
    terminou a aula? make feito e=4 n=junior
```

As marcas são suas: as aulas 1 a 5 são consultas e não deixam rastro no banco, então quem
sabe que terminou é você. Marcou sem querer? `make desmarcar e=3 n=junior`.

### `make conferir` — fiz certo?

É o comando do fim de cada aula. Ele só **lê** o banco. Este é o de quem parou no meio da
aula 6 do Júnior:

```text
Aula 6, Júnior  aulas/junior/aula-06.md

✅ clientes tem Maria Silva
✅ clientes tem João, Ana e Pedro
❌ clientes tem Lucas Rocha, com id automático (roteiro, "Inserindo em todas as colunas")
❌ clientes_backup tem só quem passa de 30 anos (roteiro, "Inserindo a partir de SELECT")

2 item(ns) para resolver. Siga o que está entre parênteses e confira de novo.
Já fez outra aula depois desta? As aulas 6 a 8 recriam as mesmas tabelas: veja docs/faq.md

make: *** [Makefile:50: conferir] Error 1
```

| Sinal | O que quer dizer |
|---|---|
| ✅ | está no banco como a aula pede |
| ❌ | falta; entre parênteses, o título do roteiro que resolve |
| ⚠️ | lembrete, para você conferir com os próprios olhos |

> `make: *** Error 1` no fim **não é defeito**: é o jeito de o `make` dizer que há ❌.

Nas aulas 1 a 5, ele confere se as tabelas que a aula usa estão como vieram (e, em algumas,
as que o roteiro cria): se alguma
mudou, os seus resultados não vão bater com os do roteiro. Nas aulas 6 a 8, confere o que
os seus comandos fizeram. Rode **antes** de ir para outra aula, porque as aulas 6 a 8
recriam as mesmas tabelas.

### Voltando na aula seguinte

1. `make subir`
2. `make status`: a linha ➡️ diz a próxima aula e o roteiro.
3. Abra o roteiro e, em outro terminal, `make psql`.

---

<a id="sequencia-das-aulas"></a>
## 🗺️ Sequência das aulas

Cada aula tem **um vídeo** e **um roteiro escrito em cinco níveis**. O caminho é sempre o mesmo:

1. Suba o banco (seção [Como começar](#como-comecar)).
2. Assista ao vídeo da aula.
3. Abra o roteiro do **seu nível** e rode os comandos no `psql`, um por um.
4. Se o roteiro tiver exercícios no fim, responda antes de passar para a próxima aula.
5. Confira (`make conferir e=N n=NIVEL`) e marque (`make feito e=N n=NIVEL`).

| Nível | Para quem | O foco |
|---|---|---|
| **Júnior** | primeiro contato com SQL | o comando básico, comentado linha a linha |
| **Pleno** | já domina o básico | funções, `CAST`, `CASE` e casos práticos |
| **Sênior** | escreve SQL no dia a dia | subconsultas, CTEs e cenários reais |
| **Especialista** | quer ir fundo na linguagem | CTEs recursivas, janelas, `LATERAL` e regex |
| **Sudoers 🛡️** | pensa como guardião dos dados | desempenho, plano de execução e segurança |

> Comece pelo **Júnior**, mesmo que já conheça SQL: os níveis seguintes partem dele. Depois suba de nível na mesma aula ou siga para a próxima, como preferir.

| # | Tema | 📺 Vídeo | Júnior | Pleno | Sênior | Especialista | Sudoers 🛡️ |
|---|---|---|---|---|---|---|---|
| 1 | SELECT: ler só o que precisa | [Leitura otimizada com SELECT](https://www.youtube.com/watch?v=Y6LnIujlbhc&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=3) | [roteiro](./aulas/junior/aula-01.md) | [roteiro](./aulas/pleno/aula-01.md) | [roteiro](./aulas/senior/aula-01.md) | [roteiro](./aulas/especialista/aula-01.md) | [roteiro](./aulas/sudoers/aula-01.md) |
| 2 | FROM e JOINs | [Acessando tabelas com FROM](https://www.youtube.com/watch?v=Kf0NUbhKmjI&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=4) | [roteiro](./aulas/junior/aula-02.md) | [roteiro](./aulas/pleno/aula-02.md) | [roteiro](./aulas/senior/aula-02.md) | [roteiro](./aulas/especialista/aula-02.md) | [roteiro](./aulas/sudoers/aula-02.md) |
| 3 | Teoria dos conjuntos | [Teoria de conjuntos](https://www.youtube.com/watch?v=YEskDoibdBQ&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=5) | [roteiro](./aulas/junior/aula-03.md) | [roteiro](./aulas/pleno/aula-03.md) | [roteiro](./aulas/senior/aula-03.md) | [roteiro](./aulas/especialista/aula-03.md) | [roteiro](./aulas/sudoers/aula-03.md) |
| 4 | Operadores | [Usando os operadores](https://www.youtube.com/watch?v=L2yPSbdaODw&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=6) | [roteiro](./aulas/junior/aula-04.md) | [roteiro](./aulas/pleno/aula-04.md) | [roteiro](./aulas/senior/aula-04.md) | [roteiro](./aulas/especialista/aula-04.md) | [roteiro](./aulas/sudoers/aula-04.md) |
| 5 | WHERE e ORDER BY | [WHERE e ORDER BY](https://www.youtube.com/watch?v=ZNzAN_MbaNw&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=7)<br>[ORDER BY (parte 2)](https://www.youtube.com/watch?v=Fc2p-uj7W4c&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=8) | [roteiro](./aulas/junior/aula-05.md) | [roteiro](./aulas/pleno/aula-05.md) | [roteiro](./aulas/senior/aula-05.md) | [roteiro](./aulas/especialista/aula-05.md) | [roteiro](./aulas/sudoers/aula-05.md) |
| 6 | Inserção de dados (INSERT) | [Inserção de dados](https://www.youtube.com/watch?v=Hj2rkoiW8WY&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=9) | [roteiro](./aulas/junior/aula-06.md) | [roteiro](./aulas/pleno/aula-06.md) | [roteiro](./aulas/senior/aula-06.md) | [roteiro](./aulas/especialista/aula-06.md) | [roteiro](./aulas/sudoers/aula-06.md) |
| 7 | Atualização de dados (UPDATE) | [Atualização de dados](https://www.youtube.com/watch?v=u8C4WDZ1y5s&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=10) | [roteiro](./aulas/junior/aula-07.md) | [roteiro](./aulas/pleno/aula-07.md) | [roteiro](./aulas/senior/aula-07.md) | [roteiro](./aulas/especialista/aula-07.md) | [roteiro](./aulas/sudoers/aula-07.md) |
| 8 | Remoção de dados (DELETE) | [Remoção de dados](https://www.youtube.com/watch?v=qQ4PyIbYOnk&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ&index=11) | [roteiro](./aulas/junior/aula-08.md) | [roteiro](./aulas/pleno/aula-08.md) | [roteiro](./aulas/senior/aula-08.md) | [roteiro](./aulas/especialista/aula-08.md) | [roteiro](./aulas/sudoers/aula-08.md) |

Todos os roteiros usam o banco `liga_sudoers`, que sobe pronto com o Docker.

### 📋 As tabelas do banco

| Tabela | Colunas | O que guarda |
|---|---|---|
| `pessoas` | `cpf`, `nome`, `dt_nast`, `sexo` | 11 pessoas; `dt_nast` é a data de nascimento e falta em algumas |
| `salarios` | `cpf`, `depart`, `salario` | 9 salários, em 3 departamentos |
| `notas` | `cpf`, `id`, `tentativa1`, `tentativa2` | 22 linhas de notas, algumas vazias |
| `datas` | `id`, `data`, `horario`, `datahorario` | 3 datas |
| `pares` e `impares` | `id` | os números pares e ímpares |
| `pessoas2` | `cpf`, `nome`, `sexo` | vazia |
| `a` e `b` | `a` / `b` | verdadeiro e falso; `b` está vazia |

No `psql`, `\d` lista as tabelas e `\d pessoas` mostra as colunas de uma delas.

> Nas aulas 6, 7 e 8 você cria uma tabela `clientes` para praticar. Ela não vem com
> o banco, e cada roteiro recria a sua. Não há problema em repetir.

---

## 📺 Recursos complementares

O [Curso de SQL Básico](https://www.youtube.com/watch?v=aQd5_vcn18U&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ) tem os vídeos de todas as aulas acima, e outros temas que ainda não têm roteiro neste repositório:

| 📺 Vídeo | Duração | O assunto | Quando assistir |
|---|---|---|---|
| [13 - Movimentação avançada de dados](https://www.youtube.com/watch?v=29w-Y5MdEdM&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ) | 5 min | `INSERT ... SELECT` e criação de tabela a partir de consulta | depois da aula 6 |
| [14 - Usando COPY](https://www.youtube.com/watch?v=IjQGM_DVEyE&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ) | 9 min | carga em massa a partir de arquivos | depois da aula 6 |
| [15 - Fazendo DDL's](https://www.youtube.com/watch?v=BRz-hU7FLr0&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ) | 14 min | `CREATE`, `ALTER` e `DROP` | depois da aula 8 |
| [16 - Criando visões e esquemas](https://www.youtube.com/watch?v=bCsTWI1luyc&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ) | 8 min | *views* e *schemas* | depois da aula 8 |
| [17 - Usando SEQUENCES](https://www.youtube.com/watch?v=5Eu1-3-GqdM&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ) | 6 min | números gerados pelo banco | depois da aula 8 |
| [18 - Usando subconsultas](https://www.youtube.com/watch?v=Y7SjN4LljfI&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ) | 6 min | uma consulta dentro de outra | antes do nível Sênior |
| [19 - Fazendo JOINs](https://www.youtube.com/watch?v=HuS5hTzjzTI&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ) | 10 min | `INNER`, `LEFT`, `RIGHT`, `FULL` e `CROSS` | junto com a aula 2 |
| [20 - Usando funções](https://www.youtube.com/watch?v=QPctU8Cu-M8&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ) | 10 min | texto, data, número e agregação | antes do nível Pleno |
| [21 - Usando GROUP BY e HAVING](https://www.youtube.com/watch?v=OqJ2-qvVWQk&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ) | 6 min | agrupar e filtrar grupos | antes do nível Pleno |
| [22 - Window Function](https://www.youtube.com/watch?v=Crspo97jZno&list=PLD3-a_5KsN3nuXukrq8kCYtxnZR4FD2nJ) | 10 min | cálculos sobre uma janela de linhas | antes do nível Especialista |

**📖 Artigos**

Para ler com calma, no Medium, ou assistir na playlist
[A História do Bit](https://www.youtube.com/playlist?list=PLN6BLxkzCZuM) (opcional):

- [Do Petróleo ao SQL](https://medium.com/@aquino.vale/cap%C3%ADtulo-05-a-ind%C3%BAstria-da-transforma%C3%A7%C3%A3o-do-petr%C3%B3leo-ao-sql-fce91374c7b0): o SQL e a transformação dos dados · [📺 vídeo](https://www.youtube.com/watch?v=LEXKfVSdZ2c&list=PLN6BLxkzCZuM)

Deixe seu like e comentário nos vídeos do YouTube, isso ajuda e incentiva nosso trabalho.

---

## 🤝 Contribuição

Contribuições são bem-vindas!
Abra uma *issue* ou envie um *pull request*.

Mudou um bloco de SQL de uma aula? Rode `python3 tests/rodar_aulas.py` (executa os blocos
num banco descartável) e `python3 tests/conferir_aulas.py` (testa o `make conferir` e o
`make status` em todas as aulas).

---

## 📜 Licença

Este projeto está licenciado sob a **Licença SUDOERS**.
