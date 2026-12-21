# CRUD - Create, Read, Update, Delete
# Exercício de estudo: as quatro operações básicas em MySQL com Python.
#
# As credenciais vêm de variáveis de ambiente (DB_HOST, DB_USER,
# DB_PASSWORD, DB_NAME), nunca ficam escritas no código.
# Todas as consultas usam parâmetros (%s), o que evita SQL Injection.

import os

import mysql.connector


def conectar():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", ""),
        database=os.environ.get("DB_NAME", "bdcrud"),
    )


# CREATE - inserir um produto
def criar(cursor, conexao, nome_produto, valor):
    comando = "INSERT INTO vendas (nome_produto, valor) VALUES (%s, %s)"
    cursor.execute(comando, (nome_produto, valor))
    conexao.commit()  # grava a alteração no banco de dados


# READ - listar os produtos
def ler(cursor):
    comando = "SELECT * FROM vendas"
    cursor.execute(comando)
    return cursor.fetchall()


# UPDATE - atualizar o valor de um produto
def atualizar(cursor, conexao, nome_produto, valor):
    comando = "UPDATE vendas SET valor = %s WHERE nome_produto = %s"
    cursor.execute(comando, (valor, nome_produto))
    conexao.commit()  # grava a alteração no banco de dados
    return cursor.rowcount


# DELETE - apagar um produto
def deletar(cursor, conexao, nome_produto):
    comando = "DELETE FROM vendas WHERE nome_produto = %s"
    cursor.execute(comando, (nome_produto,))
    conexao.commit()  # grava a alteração no banco de dados
    return cursor.rowcount


if __name__ == "__main__":
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        criar(cursor, conexao, "Coca-cola zero", 9.00)
        criar(cursor, conexao, "lasanha", 8.50)
        print("Depois do CREATE:", ler(cursor))

        atualizar(cursor, conexao, "lasanha", 10.00)
        print("Depois do UPDATE:", ler(cursor))

        deletar(cursor, conexao, "lasanha")
        print("Depois do DELETE:", ler(cursor))
    finally:
        cursor.close()
        conexao.close()
