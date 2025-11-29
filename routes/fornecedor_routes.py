from flask import Blueprint, jsonify, render_template, request

from services.fornecedor_service import *
from models.fornecedor import Fornecedor

fornecedor_routes = Blueprint('fornecedor_routes', __name__)

#rota para pagina principal de fornecedor
@fornecedor_routes.route('/', methods=["GET"])
def rota_pagina_fornecedor():
    return render_template("fornecedor.html")

#rota para listar todas as fornecedor
@fornecedor_routes.route('/fornecedores', methods=["GET"])
def rota_listar_todas_fornecedor():    
    resultado, mensagem = fornecedor_listar_todos()
    return jsonify({"dados":resultado, "mensagem":mensagem})

#rota para listar um fornecedor selecionado
@fornecedor_routes.route('/fornecedor/<int:id>', methods=["GET"])
def rota_listar_fornecedor_selecionado(id):
    resultado, mensagem = fornecedor_lista_selecionado(id)
    if resultado:
        return jsonify({"dados":resultado, "mensagem":mensagem})
    else:
        return jsonify({"Mensagem":mensagem})

# rota para salva um novo fornecedor
@fornecedor_routes.route('/fornecedor', methods=["POST"])
def rota_fornecedor_salvar_novo():
    dados = request.get_json()
    nome = dados.get("nome")
    telefone = dados.get("telefone")
    email = dados.get("email")
    fornecedor = Fornecedor(None, nome, telefone, email)
    resultado, mensagem = fornecedor_salvar_novo(fornecedor)

    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})
    
# rota alterar um registro existente
@fornecedor_routes.route('/fornecedor', methods=["PUT"])
def rota_fornecedor_alterar_existente():
    dados = request.get_json()
    id = dados.get("id")
    nome = dados.get("nome")
    telefone = dados.get("telefone")
    email = dados.get("email")
    fornecedor = Fornecedor(id, nome, telefone, email)
    resultado, mensagem = fornecedor_alterar_existente(fornecedor)

    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})


#rota para excluir um gasto existente
@fornecedor_routes.route('/fornecedor/<int:id>', methods=["DELETE"])
def rota_fornecedor_excluir_existente(id):
    resultado, mensagem = fornecedor_excluir_existente(id)
    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})
