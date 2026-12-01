# ❓ FAQ de aula — erros comuns e soluções

> ⬅️ [README principal](../README.md)

Três comandos resolvem ou explicam a maioria dos problemas:

```bash
make status                  # o banco está pronto? em que aula eu parei?
make conferir e=6 n=junior   # o que falta na aula 6 do Júnior? (troque pela sua)
make diagnostico             # relatório completo para mandar ao instrutor
```

---

## Subindo o banco

### `make: command not found`

No Windows, você provavelmente está no PowerShell: abra o terminal do **Ubuntu** e veja
[Preparando o Windows](./windows.md). No Linux, `sudo apt install make`. No Mac,
`xcode-select --install`.

### `make verificar` diz que a porta está ocupada

Outro programa está usando a porta 5434. O repositório `liga_sudoers` usa a mesma: pare-o
com `make derruba`, na pasta dele. Para usar os dois, abra o arquivo `.env` e troque
`PORTA_BANCO`.

### `permission denied while trying to connect to the Docker daemon`

No Linux, o seu usuário não está no grupo do Docker:

```bash
sudo usermod -aG docker $USER
```

Depois, **saia da sessão e entre de novo**.

### `database files are incompatible with server`

O seu banco foi criado por outra versão do PostgreSQL. Os dados estão guardados: siga
[Já usava este repositório?](../README.md#ja-usava) no README.

### Quero recomeçar do zero

⚠️ Isto **apaga** o banco e tudo que você criou nele. As marcas das aulas continuam:

```bash
make limpar && make subir
```

O `make limpar` mostra o que vai apagar e pede que você digite `APAGAR`.

---

## Durante as aulas

### `make: *** Error 1` depois do `make conferir`

Não é defeito. É o jeito de o `make` dizer que o comando encontrou pendência: leia os ❌
acima dele.

### `column ... does not exist` ou `relation ... does not exist`

1. O repositório está atualizado? Em versões antigas, alguns exemplos usavam colunas que
   o banco não tem: rode `git pull`.
2. A tabela é `clientes`, `pedidos`, `vendas`...? Ela é criada no **começo do roteiro da
   aula**. Volte e rode o primeiro bloco.
3. Confira as colunas com `\d pessoas` no `psql`.

### `table "clientes" does not exist, skipping`

É um aviso, não um erro: o `DROP TABLE IF EXISTS` não tinha o que apagar.

### O `make conferir` dizia tudo certo, e agora aponta ❌

As aulas 6 a 8 **recriam** as mesmas tabelas (`clientes`, `pedidos`...), em todos os
níveis. Se você já fez outra aula depois, o resultado da anterior não está mais no banco.
É por isso que a marca do `make feito` é à parte: ela continua lá.

### Uma tabela do curso sumiu ou mudou

O `make conferir e=0` compara as nove tabelas do curso com o original. Se você alterou uma
delas, os seus resultados não vão bater com os do roteiro. Para voltar ao original é
preciso recriar o banco, o que ⚠️ **apaga** também as tabelas que você criou:

```bash
make limpar && make subir
```

O `make limpar` mostra o que vai apagar e pede que você digite `APAGAR`.

### O `psql` não responde

Olhe o prompt. Se ele termina em `-#` (ou `'#`), o comando não acabou: falta o `;` ou
fechar uma aspa. `Ctrl+C` cancela e devolve o `=#`.

### Colei um bloco e só a primeira linha rodou

Abra o `psql` com `make psql`. Se você entrou por outro caminho, num container criado
antes desta versão, rode `make subir` uma vez: ele recria o container e mantém os dados.

### `current transaction is aborted, commands ignored`

Um comando falhou dentro de um `BEGIN`. Digite `ROLLBACK;` e refaça o bloco.

### Apaguei o arquivo `.progresso`

Só as marcas se perdem; o banco não muda. Marque de novo com `make feito`.
