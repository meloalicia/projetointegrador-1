from flask import Flask, jsonify, session, render_template
from flask_cors import CORS
from conn import conectar

from routes.categoria_routes import *
from routes.fornecedor_routes import *
from routes.usuario_routes import *
from routes.produto_routes import *
from routes.lote_routes import *
from routes.movimentacao_routes import *

from util.carga import *

app = Flask(__name__)
CORS(app)

app.secret_key = "chave-super-secreta"

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/status')
def status_server():
    try:
        conn = conectar()
        conn.close()
        mensagem = "Banco de dados conectado"
    except:
        mensagem = "Atenção, banco de dados desconectado"
    return jsonify({"mensagem": "Backend funcionando!", "Banco": mensagem})

app.register_blueprint(categoria_routes, url_prefix="/categoria")
app.register_blueprint(fornecedor_routes, url_prefix="/fornecedor")
app.register_blueprint(usuario_routes, url_prefix="/usuario")
app.register_blueprint(produto_routes, url_prefix="/produto")
app.register_blueprint(lote_routes, url_prefix="/lote")
app.register_blueprint(movimentacao_routes, url_prefix="/movimentacao")

@app.route('/carga_inicial', methods=["GET"])
def carga_inicial():
    carga_de_dados()
    return jsonify({"mensagem":"Dados incluidos"})

if __name__ == "__main__":
    app.run(debug=True)
