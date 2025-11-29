from flask import Blueprint, jsonify, render_template, request

from services.produto_service import *
from models.produto import Produto

produto_routes = Blueprint('produto_routes', __name__)

#rota para pagina principal de produto
@produto_routes.route('/', methods=["GET"])
def rota_pagina_produto():
    return render_template("produto.html")

#rota para listar todos os produto
@produto_routes.route('/produtos', methods=["GET"])
def rota_listar_todas_produto():    
    resultado, mensagem = produto_listar_todos()
    return jsonify({"dados":resultado, "mensagem":mensagem})

#rota para listar um produto selecionado
@produto_routes.route('/produto/<int:id>', methods=["GET"])
def rota_listar_produto_selecionado(id):
    resultado, mensagem = produto_lista_selecionado(id)
    if resultado:
        return jsonify({"dados":resultado, "mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})

# rota para salva um novo produto
@produto_routes.route('/produto', methods=["POST"])
def rota_produto_salvar_novo():
    dados = request.get_json()
    idcategoria = dados.get("idcategoria")
    nome = dados.get("nome")
    descricao = dados.get("descricao")
    controleValidade = dados.get("controleValidade")
    estoqueMinimo = dados.get("estoqueMinimo")
    produto = Produto(None, idcategoria, nome, descricao, controleValidade, estoqueMinimo)
    resultado, mensagem = produto_salvar_novo(produto)

    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})
    
# rota alterar um registro existente
@produto_routes.route('/produto', methods=["PUT"])
def rota_produto_alterar_existente():
    dados = request.get_json()
    id = dados.get("id")
    idcategoria = dados.get("idcategoria")
    nome = dados.get("nome")
    descricao = dados.get("descricao")
    controleValidade = dados.get("controleValidade")
    estoqueMinimo = dados.get("estoqueMinimo")
    produto = Produto(id, idcategoria, nome, descricao, controleValidade, estoqueMinimo)
    resultado, mensagem = produto_alterar_existente(produto)

    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})


#rota para excluir um registro existente
@produto_routes.route('/produto/<int:id>', methods=["DELETE"])
def rota_produto_excluir_existente(id):
    resultado, mensagem = produto_excluir_existente(id)
    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})

#rota para listar um produto selecionado
@produto_routes.route('/alerta_estoque', methods=["GET"])
def rota_listar_produto_alerta_estoque():
    resultado, mensagem = produto_lista_alerta_estoque()
    if resultado:
        return jsonify({"dados":resultado, "mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})

#rota para listar um produto selecionado
@produto_routes.route('/alerta_validade', methods=["GET"])
def rota_listar_produto_alerta_validade():
    resultado, mensagem = produto_lista_alerta_validade()
    if resultado:
        return jsonify({"dados":resultado, "mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})
