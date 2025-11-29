from util.sqlbuilder import *
from datetime import datetime
from models.lote import *
from models.usuario import *
from services.lote_service import lote_lista_selecionado
from services.usuario_service import usuario_lista_selecionado

class Movimentacao:
# definição da tabela que vai salvar os dados 
    __tabela_banco__ = "MOVIMENTACAO"

    # relacionando nome da classe com o nome do campo na tabela
    __campos_tabela__ = {
        "id":"IDMOVIMENTACAO"
        ,"idlote":"IDLOTE"
        ,"idusuario":"IDUSUARIO"
        ,"dataMovimentacao":"DATA_MOVIMENTOCAO"
        ,"tipo":"TIPO"
        ,"quantidade":"QUANTIDADE"
        ,"valorUnitario":"VALOR_UNITARIO"
        ,"motivo":"MOTIVO"
    }

    # definição dos campos chave da tabela
    __campos_chave__ = ["id"]

    def __init__(self, id, idlote, idusuario, dataMovimentacao, tipo, quantidade, valorUnitario, motivo):
        self.id = id
        self.idlote = idlote
        self.idusuario = idusuario
        self.dataMovimentacao = dataMovimentacao
        self.tipo = tipo
        self.quantidade = quantidade 
        self.valorUnitario =  valorUnitario
        self.motivo = motivo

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
            movimentacao = cls(row["IDMOVIMENTACAO"], row["IDLOTE"], row["IDUSUARIO"], row["DATA_MOVIMENTOCAO"], row["TIPO"], row["QUANTIDADE"], row["VALOR_UNITARIO"], row["MOTIVO"])
        else:
            movimentacao = cls(row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7])
        return movimentacao

    def to_insert_db(self):
        """
        Esse metodo retorna um tupla com os valores a serem usado para insert do banco de dados, 
        deve retornar os campos na ordem do insert e não tem o id, porque o id é gerado pelo banco de dados
        """
        return (self.idlote, self.idusuario, self.dataMovimentacao, self.tipo, self.quantidade, self.valorUnitario, self.motivo)

    def to_update_db(self):
        """
        Esse metodo retorna um tupla com os valores a serem usado para update do banco de dados, 
        deve retornar os campos na ordem do update e o id no final, porque o id é usado no where que vem depois dos valores
        """
        return (self.idlote, self.idusuario, self.dataMovimentacao, self.tipo, self.quantidade, self.valorUnitario, self.motivo, self.id)

    def to_dict(self):
        dataMovimentacao_formatada = datetime.strftime(self.dataMovimentacao, "%Y-%m-%d")
        dataMovimentacao_formatada2 = datetime.strftime(self.dataMovimentacao, "%d/%m/%Y")

        lote, mensagem = lote_lista_selecionado(self.idlote)
        if not lote:
            lote = {"numero":"nao encontrado"}

        usuario, mensagem = categoria_lista_selecionado(self.idusuario)
        if not usuario:
            usuario = {"nome":"nao encontrado"}

        return {"id":self.id
                , "idlote": self.idlote
                , "lote": lote
                , "idusuario": self.idusuario
                , "usuario": usuario
                , "dataMovimentacao": dataMovimentacao_formatada
                , "dataMovimentacao2":dataMovimentacao_formatada2
                , "tipo": self.tipo
                , "quantidade": self.quantidade
                , "valorUnitario": self.valorUnitario
                , "motivo": self.motivo
            }
    
    def get_SQLBuilder():
        """
        Esse metodo retorna objeto que monta os comandos sql de acordo com o nome da tabela e campos declarados no inicio da classe
        """
        return SQLBuilder(Movimentacao.__tabela_banco__, Movimentacao.__campos_tabela__, Movimentacao.__campos_chave__)    