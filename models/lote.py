from util.sqlbuilder import *
from datetime import datetime
from models.produto import *
from models.fornecedor import *
from services.produto_service import produto_lista_selecionado
from services.fornecedor_service import fornecedor_lista_selecionado

class Lote:
# definição da tabela que vai salvar os dados 
    __tabela_banco__ = "LOTE"

    # relacionando nome da classe com o nome do campo na tabela
    __campos_tabela__ = {
        "id":"IDLOTE"
        ,"idproduto":"IDPRODUTO"
        ,"idfornecedor":"IDFORNECEDOR"
        ,"dataCadastro":"DATA_CADASTRO"
        ,"dataValidade":"DATA_VALIDADE"
        ,"numero":"NUMERO"
        ,"quantidade":"QUANTIDADE"
    }

    # definição dos campos chave da tabela
    __campos_chave__ = ["id"]

    def __init__(self, id, idproduto, idfornecedor, dataCadastro, dataValidade, numero, quantidade):
        self.id = id
        self.idproduto = idproduto
        self.idfornecedor = idfornecedor
        self.dataCadastro = dataCadastro 
        self.dataValidade = dataValidade
        self.numero = numero
        self.quantidade = quantidade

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
            lote = cls(row["IDLOTE"], row["IDPRODUTO"], row["IDFORNECEDOR"], row["DATA_CADASTRO"], row["DATA_VALIDADE"], row["NUMERO"], row["QUANTIDADE"])
        else:
            lote = cls(row[0], row[1], row[2], row[3], row[4], row[5], row[6])
        return lote

    def to_insert_db(self):
        """
        Esse metodo retorna um tupla com os valores a serem usado para insert do banco de dados, 
        deve retornar os campos na ordem do insert e não tem o id, porque o id é gerado pelo banco de dados
        """
        return (self.idproduto, self.idfornecedor, self.dataCadastro, self.dataValidade, self.numero, self.quantidade)

    def to_update_db(self):
        """
        Esse metodo retorna um tupla com os valores a serem usado para update do banco de dados, 
        deve retornar os campos na ordem do update e o id no final, porque o id é usado no where que vem depois dos valores
        """
        return (self.idproduto, self.idfornecedor, self.dataCadastro, self.dataValidade, self.numero, self.quantidade, self.id)

    def to_dict(self):
        dataCadastro_formatada = datetime.strftime(self.dataCadastro, "%Y-%m-%d")
        dataCadastro_formatada2 = datetime.strftime(self.dataCadastro, "%d/%m/%Y")
        dataValidade_formatada = datetime.strftime(self.dataValidade, "%Y-%m-%d")
        dataValidade_formatada2 = datetime.strftime(self.dataValidade, "%d/%m/%Y")

        produto, mensagem = produto_lista_selecionado(self.idproduto)
        if not produto:
            produto = {"nome":"nao encontrado"}
        
        fornecedor, mensagem = fornecedor_lista_selecionado(self.idfornecedor)
        if not fornecedor: fornecedor = {"nome":"nao encontrado"}

        return {"id": self.id
                , "idproduto": self.idproduto
                , "produto": produto
                , "idfornecedor": self.idfornecedor
                , "fornecedor": fornecedor
                , "dataCadastro": dataCadastro_formatada
                , "dataCadastro2": dataCadastro_formatada2
                , "dataValidade": dataValidade_formatada
                , "dataValidade2": dataValidade_formatada2
                , "numero": self.numero
                , "quantidade": self.quantidade
            }
    
    def get_SQLBuilder():
        """
        Esse metodo retorna objeto que monta os comandos sql de acordo com o nome da tabela e campos declarados no inicio da classe
        """
        return SQLBuilder(Lote.__tabela_banco__, Lote.__campos_tabela__, Lote.__campos_chave__)    