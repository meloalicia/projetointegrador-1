from util.sqlbuilder import *
from datetime import datetime

class Categoria:
    # definição da tabela que vai salvar os dados 
    __tabela_banco__ = "CATEGORIA"

    # relacionando nome da classe com o nome do campo na tabela
    __campos_tabela__ = {
        "id":"IDCATEGORIA"
        ,"nome":"NOME"
    }

    # definição dos campos chave da tabela
    __campos_chave__ = ["id"]

    def __init__(self, id, nome):
        self.id = id
        self.nome = nome

    @classmethod
    def from_db(cls, row):
        """
        Esse metodo pega a linha do curso e converte um objeto gasto
        cls é como se fosse o self
        row é a linha do fechall ou o resultado do fechone

        Podendo ainda usar um dic ou tupla
        exemplo (dic): {"id":1, "descricao":"ifood", "categoria":"alimentacao", "valor":10, "data":"25/09/2025"}
        exemplo (tupla): (1, "ifood", "alimentacao", 10, '25/09/2025')
        """
        if isinstance(row, dict):
            categoria = cls(row["IDCATEGORIA"], row["NOME"])
        else:
            categoria = cls(row[0], row[1])
        return categoria

    def to_insert_db(self):
        """
        Esse metodo retorna um tupla com os valores a serem usado para insert do banco de dados, 
        deve retornar os campos na ordem do insert e não tem o id, porque o id é gerado pelo banco de dados
        """
        return (self.nome,)

    def to_update_db(self):
        """
        Esse metodo retorna um tupla com os valores a serem usado para update do banco de dados, 
        deve retornar os campos na ordem do update e o id no final, porque o id é usado no where que vem depois dos valores
        """
        #data_tratada = datetime.strptime(self.data, "%d/%m/%Y").strftime("%Y-%m-%d")
        return (self.nome, self.id,)

    def to_dict(self):
        return {"id":self.id
                , "nome": self.nome
            }
    
    def get_SQLBuilder():
        """
        Esse metodo retorna objeto que monta os comandos sql de acordo com o nome da tabela e campos declarados no inicio da classe
        """
        return SQLBuilder(Categoria.__tabela_banco__, Categoria.__campos_tabela__, Categoria.__campos_chave__)    