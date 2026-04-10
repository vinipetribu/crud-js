from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import os
import crud
from schemas import validar_registro

app = Flask(__name__)
CORS(app)

FRONTEND_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "frontend")


@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")

@app.route("/<path:filename>")
def static_files(filename):
    return send_from_directory(FRONTEND_DIR, filename)


# POST /registros
@app.route("/registros", methods=["POST"])
def criar_registro():
    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "Body JSON obrigatório."}), 400

    erros = validar_registro(dados, exigir_todos=True)
    if erros:
        return jsonify({"erros": erros}), 400

    if crud.nome_ja_existe(dados["nome"]):
        return jsonify({"erro": "Já existe um registro com esse nome."}), 409

    novo = crud.criar(dados)
    return jsonify(novo), 201


# GET /registros
@app.route("/registros", methods=["GET"])
def listar_registros():
    return jsonify(crud.listar()), 200


# GET /registros/<id>
@app.route("/registros/<string:registro_id>", methods=["GET"])
def buscar_registro(registro_id):
    registro = crud.buscar(registro_id)
    if not registro:
        return jsonify({"erro": "Registro não encontrado."}), 404
    return jsonify(registro), 200


# PUT /registros/<id>
@app.route("/registros/<string:registro_id>", methods=["PUT"])
def atualizar_registro(registro_id):
    if not crud.buscar(registro_id):
        return jsonify({"erro": "Registro não encontrado."}), 404

    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "Body JSON obrigatório."}), 400

    erros = validar_registro(dados, exigir_todos=False)
    if erros:
        return jsonify({"erros": erros}), 400

    if "nome" in dados and crud.nome_ja_existe(dados["nome"], ignorar_id=registro_id):
        return jsonify({"erro": "Já existe um registro com esse nome."}), 409

    atualizado = crud.atualizar(registro_id, dados)
    return jsonify(atualizado), 200


# DELETE /registros/<id>
@app.route("/registros/<string:registro_id>", methods=["DELETE"])
def excluir_registro(registro_id):
    if not crud.excluir(registro_id):
        return jsonify({"erro": "Registro não encontrado."}), 404
    return jsonify({"mensagem": "Registro excluído com sucesso."}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)
