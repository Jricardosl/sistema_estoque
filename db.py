import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Cobrakai01@",
        database="loja_estoque"
    )
