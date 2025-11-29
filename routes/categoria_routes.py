from flask import Blueprint, jsonify, render_template, request

from services.categoria_service import *
from models.categoria import Categoria

categoria_routes = Blueprint('categoria_routes', __name__)

#rota para pagina principal de categoria
@categoria_routes.route('/', methods=["GET"])
def rota_pagina_categoria():
    return render_template("categoria.html")

#rota para listar todas as categoria
@categoria_routes.route('/categorias', methods=["GET"])
def rota_listar_todas_categoria():    
    resultado, mensagem = categoria_listar_todos()
    return jsonify({"dados":resultado, "mensagem":mensagem})

#rota para listar uma categoria selecionada
@categoria_routes.route('/categoria/<int:id>', methods=["GET"])
def rota_listar_categoria_selecionado(id):
    resultado, mensagem = categoria_lista_selecionado(id)
    if resultado:
        return jsonify({"dados":resultado, "mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})

# rota para salva uma nova categoria
@categoria_routes.route('/categoria', methods=["POST"])
def rota_fornecedor_salvar_novo():
    print("aqui")
    dados = request.get_json()
    nome = dados.get("nome")
    categoria = Categoria(None, nome)
    resultado, mensagem = categoria_salvar_novo(categoria)

    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})
    
# rota alterar um gasto existente
@categoria_routes.route('/categoria', methods=["PUT"])
def rota_categoria_alterar_existente():
    dados = request.get_json()
    id = dados.get("id")
    nome = dados.get("nome")
    categoria = Categoria(id, nome)
    resultado, mensagem = categoria_alterar_existente(categoria)

    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})


#rota para excluir um gasto existente
@categoria_routes.route('/categoria/<int:id>', methods=["DELETE"])
def rota_categoria_excluir_existente(id):
    resultado, mensagem = categoria_excluir_existente(id)
    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})
