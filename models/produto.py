from util.sqlbuilder import *
from datetime import datetime
from models.categoria import *
from services.categoria_service import categoria_lista_selecionado

class Produto:
    # definição da tabela que vai salvar os dados 
    __tabela_banco__ = "PRODUTO"

    # relacionando nome da classe com o nome do campo na tabela
    __campos_tabela__ = {
        "id":"IDPRODUTO"
        ,"idcategoria":"IDCATEGORIA"
        ,"nome":"NOME"
        ,"descricao":"DESCRICAO"
        ,"controleValidade":"CONTROLE_VALIDADE"
        ,"estoqueMinimo":"ESTOQUE_MINIMO"
    }

    # definição dos campos chave da tabela
    __campos_chave__ = ["id"]

    def __init__(self, id, idcategoria, nome, descricao, controleValidade, estoqueMinimo):
        self.id = id
        self.idcategoria = idcategoria
        self.nome = nome
        self.descricao = descricao
        self.controleValidade = controleValidade
        self.estoqueMinimo = estoqueMinimo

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
            produto = cls(row["IDPRODUTO"], row["IDCATEGORIA"], row["NOME"], row["DESCRICAO"], row["CONTROLE_VALIDADE"], row["ESTOQUE_MINIMO"])
        else:
            produto = cls(row[0], row[1], row[2], row[3], row[4], row[5])
        return produto

    def to_insert_db(self):
        """
        Esse metodo retorna um tupla com os valores a serem usado para insert do banco de dados, 
        deve retornar os campos na ordem do insert e não tem o id, porque o id é gerado pelo banco de dados
        """
        return (self.idcategoria, self.nome, self.descricao, self.controleValidade, self.estoqueMinimo)

    def to_update_db(self):
        """
        Esse metodo retorna um tupla com os valores a serem usado para update do banco de dados, 
        deve retornar os campos na ordem do update e o id no final, porque o id é usado no where que vem depois dos valores
        """
        return (self.idcategoria, self.nome, self.descricao, self.controleValidade, self.estoqueMinimo, self.id)

    def to_dict(self):

        categoria, mensagem = categoria_lista_selecionado(self.idcategoria)
        if not categoria:
            categoria = {"nome":"nao encontrado"}

        return {"id":self.id
                , "idcategoria": self.idcategoria
                , "categoria": categoria
                , "nome": self.nome
                , "descricao": self.descricao
                , "controleValidade": self.controleValidade
                , "estoqueMinimo": self.estoqueMinimo
            }
    
    def get_SQLBuilder():
        """
        Esse metodo retorna objeto que monta os comandos sql de acordo com o nome da tabela e campos declarados no inicio da classe
        """
        return SQLBuilder(Produto.__tabela_banco__, Produto.__campos_tabela__, Produto.__campos_chave__)    