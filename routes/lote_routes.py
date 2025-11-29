from flask import Blueprint, jsonify, render_template, request

from services.lote_service import *
from models.lote import Lote

lote_routes = Blueprint('lote_routes', __name__)

#rota para pagina principal de lote
@lote_routes.route('/', methods=["GET"])
def rota_pagina_lote():
    return render_template("lote.html")

#rota para listar todos os lote
@lote_routes.route('/lotes', methods=["GET"])
def rota_listar_todas_lote():    
    resultado, mensagem = lote_listar_todos()
    return jsonify({"dados":resultado, "mensagem":mensagem})

#rota para listar um lote selecionado
@lote_routes.route('/lote/<int:id>', methods=["GET"])
def rota_listar_lote_selecionado(id):
    resultado, mensagem = lote_lista_selecionado(id)
    if resultado:
        return jsonify({"dados":resultado, "mensagem":mensagem})
    else:
        return jsonify({"Mensagem":mensagem})

# rota para salva um novo lote
@lote_routes.route('/lote', methods=["POST"])
def rota_lote_salvar_novo():
    dados = request.get_json()
    idproduto = dados.get("idproduto")
    idfornecedor = dados.get("idfornecedor")
    dataCadastro = dados.get("dataCadastro")
    dataValidade = dados.get("dataValidade")
    numero = dados.get("numero")
    quantidade = dados.get("quantidade")
    lote = Lote(None, idproduto, idfornecedor, dataCadastro, dataValidade, numero, quantidade)
    resultado, mensagem = lote_salvar_novo(lote)

    if resultado:
        return jsonify({"Mensagem":mensagem})
    else:
        return jsonify({"Mensagem":mensagem})
    
# rota alterar um registro existente
@lote_routes.route('/lote', methods=["PUT"])
def rota_lote_alterar_existente():
    dados = request.get_json()
    id = dados.get("id")
    idproduto = dados.get("idproduto")
    idfornecedor = dados.get("idfornecedor")
    dataCadastro = dados.get("dataCadastro")
    dataValidade = dados.get("dataValidade")
    numero = dados.get("numero")
    quantidade = dados.get("quantidade")
    lote = Lote(id, idproduto, idfornecedor, dataCadastro, dataValidade, numero, quantidade)
    resultado, mensagem = lote_alterar_existente(lote)

    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})


#rota para excluir um registro existente
@lote_routes.route('/lote/<int:id>', methods=["DELETE"])
def rota_lote_excluir_existente(id):
    resultado, mensagem = lote_excluir_existente(id)
    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})

#rota para listar um lote por filtro
@lote_routes.route('/numero/<int:numero>', methods=["GET"])
def rota_listar_lote_por_numero_lote(numero):
    resultado, mensagem = lote_lista_por_numero_lote(numero)
    if resultado:
        return jsonify({"dados":resultado, "mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})
    
#rota para listar um lote por filtro
@lote_routes.route('/produto/<int:idproduto>', methods=["GET"])
def rota_listar_lote_por_produto(idproduto):
    resultado, mensagem = lote_lista_por_produto(idproduto)
    if resultado:
        return jsonify({"dados":resultado, "mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})
    
#rota para listar um lote por filtro
@lote_routes.route('/fornecedor/<int:idfornecedor>', methods=["GET"])
def rota_listar_lote_por_fornecedor(idfornecedor):
    resultado, mensagem = lote_lista_por_fornecedor(idfornecedor)
    if resultado:
        return jsonify({"dados":resultado, "mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})
    
#rota para listar um lote por filtro (json)
@lote_routes.route('/validade', methods=["GET"])
def rota_listar_lote_por_validade():
    dados = request.get_json()
    dataValidade_inicial = dados.get("dataValidade_inicial")
    dataValidade_final = dados.get("dataValidade_final")
    resultado, mensagem = lote_lista_por_validade(dataValidade_inicial, dataValidade_final)
    if resultado:
        return jsonify({"dados":resultado, "mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})