# CRUD em Python com MySQL

Exercício de estudo das quatro operações básicas em banco de dados (Create, Read, Update, Delete) usando Python e MySQL, com uma tabela simples de vendas.

## Tecnologias

- Python 3
- MySQL 8.0
- `mysql-connector-python`

## Banco de dados

```sql
CREATE DATABASE IF NOT EXISTS bdcrud;
USE bdcrud;

CREATE TABLE vendas (
    id_venda     INT AUTO_INCREMENT PRIMARY KEY,
    nome_produto VARCHAR(100)  NOT NULL,
    valor        DECIMAL(10,2) NOT NULL CHECK (valor >= 0)
);
```

O script completo está em [`schema.sql`](schema.sql).

## O que o código demonstra

| Operação | SQL | Observação |
|---|---|---|
| Create | `INSERT` | inclui um produto e confirma com `commit()` |
| Read | `SELECT` | lista os registros com `fetchall()` |
| Update | `UPDATE ... WHERE` | altera o valor de um produto |
| Delete | `DELETE ... WHERE` | remove um produto |

Todas as consultas usam **parâmetros** (`%s`) em vez de montar o SQL com texto, o que evita SQL Injection:

```python
cursor.execute(
    "INSERT INTO vendas (nome_produto, valor) VALUES (%s, %s)",
    (nome_produto, valor),
)
```

## Como executar

```bash
pip install mysql-connector-python
mysql -u root -p < schema.sql
```

Defina as credenciais em variáveis de ambiente (nunca no código):

```bash
export DB_HOST=localhost DB_USER=root DB_PASSWORD=sua_senha DB_NAME=bdcrud
python CRUD.py
```

## Aprendizados

- Conexão Python ↔ MySQL e ciclo `cursor` → `execute` → `commit`.
- Diferença entre comandos de leitura e de escrita (que exigem `commit`).
- Consultas parametrizadas para segurança.
