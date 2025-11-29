import mysql.connector

def conectar():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="DBPROJETOINTEGRADOR"
        )
    except Exception as e:
        print(F"Erro ao conectar com o banco de dados [{e}]")