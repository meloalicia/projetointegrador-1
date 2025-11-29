from flask import Blueprint, jsonify, render_template, request, session
from werkzeug.security import generate_password_hash, check_password_hash

from services.usuario_service import *
from models.usuario import Usuario

usuario_routes = Blueprint('usuario_routes', __name__)

# rota para pagina principal de usuario
@usuario_routes.route('/', methods=["GET"])
def rota_pagina_usuario():
    return render_template("usuario.html")

# rota para listar todos os usuario
@usuario_routes.route('/usuarios', methods=["GET"])
def rota_listar_todas_usuario():    
    resultado, mensagem = usuario_listar_todos()
    return jsonify({"dados":resultado, "mensagem":mensagem})

# rota para listar um usuario selecionado
@usuario_routes.route('/usuario/<int:id>', methods=["GET"])
def rota_listar_usuario_selecionado(id):
    resultado, mensagem = usuario_lista_selecionado(id)
    if resultado:
        return jsonify({"dados":resultado, "mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})

# rota para salva um novo usuario
@usuario_routes.route('/usuario', methods=["POST"])
def rota_usuario_salvar_novo():
    dados = request.get_json()
    nome = dados.get("nome")
    email = dados.get("email")
    senha = dados.get("senha")

    # escondendo a senha do usuario
    senha_hash = generate_password_hash(senha)

    usuario = Usuario(None, nome, email, senha_hash)
    resultado, mensagem = usuario_salvar_novo(usuario)

    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})
    
# rota alterar um registro existente
@usuario_routes.route('/usuario', methods=["PUT"])
def rota_usuario_alterar_existente():
    dados = request.get_json()
    id = dados.get("id")
    nome = dados.get("nome")
    email = dados.get("email")
    senha = dados.get("senha")

    # escondendo a senha do usuario
    senha_hash = generate_password_hash(senha)

    usuario = Usuario(id, nome, email, senha_hash)
    resultado, mensagem = usuario_alterar_existente(usuario)

    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})

# rota para excluir um registro existente
@usuario_routes.route('/usuario/<int:id>', methods=["DELETE"])
def rota_usuario_excluir_existente(id):
    resultado, mensagem = usuario_excluir_existente(id)
    if resultado:
        return jsonify({"mensagem":mensagem})
    else:
        return jsonify({"mensagem":mensagem})

# rota para exibir a pagina de login (GET)
@usuario_routes.route('/login', methods=["GET"])
def rota_usuario_login_get():  # NOME ALTERADO
    return render_template("login.html")

# rota para validar usuario e senha (POST)
@usuario_routes.route('/login', methods=["POST"])
def rota_usuario_login_post():  # NOME ALTERADO
    dados = request.get_json()
    email = dados.get("email")
    senha = dados.get("senha")

    usuario, mensagem = usuario_login(email)

    if usuario:
        if check_password_hash(usuario.senha, senha):
            session["usuario"] = usuario.nome
            session["idusuario"] = usuario.id
            session["app_login_realizado"] = True
            resultado = True
            mensagem = "Login realizado com sucesso"
        else:
            session.pop("usuario", None)    
            session.pop("idusuario", None)    
            session.pop("app_login_realizado", None)
            resultado = False
            mensagem = "Usuário e senha inválidos"
    else:
        session.pop("usuario", None)    
        session.pop("idusuario", None)    
        session.pop("app_login_realizado", None)
        resultado = False
        mensagem = "Usuário e senha inválidos"

    return jsonify({"success": resultado, "mensagem": mensagem})

# rota para remover a sessão do usuario
@usuario_routes.route('/logoff', methods=["GET"])
def rota_usuario_logoff():
    session.pop("usuario", None)    
    session.pop("idusuario", None)    
    session.pop("app_login_realizado", None)
    return render_template("login.html")