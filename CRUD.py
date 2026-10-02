#CRUD- Create, Read, Update, Delete

#Ass. tire o comando de comentário para executar a função desejada

import mysql.connector

conexão = mysql.connector.connect(
    host="",
    user="root",
    password=".",
    database= "bdcrud",
)

cursor = conexão.cursor()

#CREATE
# nome_produto = "Coca-cola zero"
# valor = 9.00
# comando = f'INSERT INTO vendas (nome_produto, valor) VALUES ("{nome_produto}", {valor})'
# cursor.execute(comando)
# conexão.commit() #para editar o banco de dados


#READ

# comando = f'SELECT * FROM vendas'
# cursor.execute(comando)
# resultado = cursor.fetchall()
# print(resultado)

# Update - atualizar informações na tabela de dados

# nome_produto = "lasanha"
# valor = 10.00
# comando = f'UPDATE vendas SET valor = {valor} WHERE nome_produto = "{nome_produto}"'
# cursor.execute(comando)
# conexão.commit() #edita o banco de dados

#DELETE - deletar informações na tabela de dados    

# nome_produto = "lasanha"
# comando = f'DELETE FROM vendas WHERE nome_produto = "{nome_produto}"'
# cursor.execute(comando)
# conexão.commit() #edita o banco de dados