from flask import Blueprint, jsonify, render_template, request

from services.movimentacao_service import *
from models.movimentacao import Movimentacao

movimentacao_routes = Blueprint('movimentacao_routes', __name__)

#rota para pagina principal de lote
@movimentacao_routes.route('/', methods=["GET"])
def rota_pagina_movimentacao():
    return render_template("lote.html")

#rota para listar todos os lote
@movimentacao_routes.route('/movimentacoes', methods=["GET"])
def rota_listar_todas_movimentacao():    
    resultado, mensagem = movimentacao_listar_todos()
    return jsonify({"dados":resultado, "mensagem":mensagem})

#rota para listar um lote selecionado
@movimentacao_routes.route('/movimentacao/<int:id>', methods=["GET"])
def rota_listar_movimentacao_selecionado(id):
    resultado, mensagem = movimentacao_lista_selecionado(id)
    if resultado:
        return jsonify({"dados":resultado, "mensagem":mensagem})
    else:
        return jsonify({"Mensagem":mensagem})

# rota para salva um novo lote
@movimentacao_routes.route('/movimentacao', methods=["POST"])
def rota_movimentacao_salvar_novo():
    dados = request.get_json()
    idlote = dados.get("idlote")
    idusuario = dados.get("idusuario")
    dataMovimentacao = dados.get("dataMovimentacao")
    tipo = dados.get("tipo")
    quantidade = dados.get("quantidade")
    valorUnitario = dados.get("valorUnitario")
    motivo = dados.get("motivo")
    movimentacao = Movimentacao(None, idlote, idusuario, dataMovimentacao, tipo, quantidade, valorUnitario, motivo)
    resultado, mensagem = movimentacao_salvar_novo(movimentacao)

    if resultado:
        return jsonify([{"Mensagem":mensagem}])
    else:
        return jsonify([{"Mensagem":mensagem}])
    
# rota alterar um registro existente
@movimentacao_routes.route('/movimentacao', methods=["PUT"])
def rota_movimentacao_alterar_existente():
    dados = request.get_json()
    id = dados.get("id")
    idlote = dados.get("idlote")
    idusuario = dados.get("idusuario")
    dataMovimentacao = dados.get("dataMovimentacao")
    tipo = dados.get("tipo")
    quantidade = dados.get("quantidade")
    valorUnitario = dados.get("valorUnitario")
    motivo = dados.get("motivo")
    movimentacao = Movimentacao(id, idlote, idusuario, dataMovimentacao, tipo, quantidade, valorUnitario, motivo)

    resultado, mensagem = movimentacao_alterar_existente(movimentacao)

    if resultado:
        return jsonify([{"Mensagem":mensagem}])
    else:
        return jsonify([{"Mensagem":mensagem}])


#rota para excluir um registro existente
@movimentacao_routes.route('/movimentacao/<int:id>', methods=["DELETE"])
def rota_movimentacao_excluir_existente(id):
    resultado, mensagem = movimentacao_excluir_existente(id)
    if resultado:
        return jsonify([{"Mensagem":mensagem}])
    else:
        return jsonify([{"Mensagem":mensagem}])


@movimentacao_routes.route('/pesquisa', methods=["GET"])
def rota_movimentacao_listar_filtros():
    dados = request.get_json()
    idproduto = dados.get("idproduto")
    idcategoria = dados.get("idcategoria")
    idlote = dados.get("idlote")
    idmovimentacao = dados.get("idmovimentacao")
    tipo = dados.get("tipo")
    idfornecedor = dados.get("idfornecedor")
    idusuario = dados.get("idusuario")
    dataMovimentacao_ini = dados.get("data_inicial")
    dataMovimentacao_fim = dados.get("data_final")
    filtro = []
    valor = []

    if idproduto:
        filtro.append("IDPRODUTO = %s")
        valor.append(idproduto)

    if idcategoria:
        filtro.append("IDCATEGORIA = %s")
        valor.append(idcategoria)

    if idlote:
        filtro.append("IDLOTE = %s")
        valor.append(idlote)

    if idmovimentacao:
        filtro.append("IDMOVIMENTACAO = %s")
        valor.append(idmovimentacao)

    if tipo:
        filtro.append("TIPO = %s")
        valor.append(tipo)

    if idfornecedor:
        filtro.append("IDFORNECEDOR = %s")
        valor.append(idfornecedor)

    if idusuario:
        filtro.append("IDUSUARIO = %s")
        valor.append(idusuario)

    if dataMovimentacao_ini and dataMovimentacao_fim:
        filtro.append("DATA_MOVIMENTOCAO >= %s")
        filtro.append("DATA_MOVIMENTOCAO <= %s")
        valor.append(dataMovimentacao_ini)
        valor.append(dataMovimentacao_fim)

    resultado, mensagem = movimentacao_listar_filtros(filtro, valor)
    return jsonify({"dados":resultado, "mensagem":mensagem})