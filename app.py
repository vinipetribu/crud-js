from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import re
import uuid
import os

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route("/")
def index():
    return send_from_directory(BASE_DIR, "index.html")

# ── Dados em memória ──────────────────────────────────────────────────────────
registros = {}

CATEGORIAS_VALIDAS = {"tecnologia", "saude", "educacao", "financas", "outros"}
STATUS_VALIDOS     = {"ativo", "inativo"}

# ── Helpers de validação ──────────────────────────────────────────────────────
def tem_char_especial_proibido(texto):
    """Permite letras, números, espaços e acentos. Proíbe: < > " ' ; & / \ |"""
    return bool(re.search(r'[<>"\';&/\\|]', texto))

def nome_ja_existe(nome, ignorar_id=None):
    for rid, reg in registros.items():
        if rid != ignorar_id and reg["nome"].lower() == nome.lower():
            return True
    return False

def validar_campos(dados, exigir_todos=True):
    """
    Retorna lista de erros de validação.
    exigir_todos=True  → usado no POST (todos os campos obrigatórios)
    exigir_todos=False → usado no PUT (valida só os campos enviados)
    """
    erros = []
    campos_permitidos = {"nome", "descricao", "categoria", "status"}

    # Campos não permitidos
    extras = set(dados.keys()) - campos_permitidos
    if extras:
        erros.append(f"Campos não permitidos: {', '.join(extras)}")

    if exigir_todos:
        for campo in campos_permitidos:
            if campo not in dados or dados[campo] is None or dados[campo] == "":
                erros.append(f"Campo obrigatório ausente: {campo}")

    # Validações individuais (só se o campo está presente)
    nome = dados.get("nome")
    if nome is not None:
        if len(nome.strip()) < 3:
            erros.append("nome deve ter no mínimo 3 caracteres.")
        if tem_char_especial_proibido(nome):
            erros.append("nome contém caracteres especiais proibidos (< > \" ' ; & / \\ |).")

    descricao = dados.get("descricao")
    if descricao is not None:
        if len(descricao) > 500:
            erros.append("descricao não pode ultrapassar 500 caracteres.")

    categoria = dados.get("categoria")
    if categoria is not None:
        if categoria.lower() not in CATEGORIAS_VALIDAS:
            erros.append(f"categoria inválida. Valores aceitos: {sorted(CATEGORIAS_VALIDAS)}.")

    status = dados.get("status")
    if status is not None:
        if status.lower() not in STATUS_VALIDOS:
            erros.append(f"status inválido. Valores aceitos: {sorted(STATUS_VALIDOS)}.")

    return erros

# ── Endpoints ─────────────────────────────────────────────────────────────────

# POST /registros ─ Cria um novo registro
@app.route("/registros", methods=["POST"])
def criar_registro():
    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "Body JSON obrigatório."}), 400

    erros = validar_campos(dados, exigir_todos=True)
    if erros:
        return jsonify({"erros": erros}), 400

    if nome_ja_existe(dados["nome"]):
        return jsonify({"erro": "Já existe um registro com esse nome."}), 409

    novo_id = str(uuid.uuid4())
    registros[novo_id] = {
        "id":        novo_id,
        "nome":      dados["nome"].strip(),
        "descricao": dados["descricao"],
        "categoria": dados["categoria"].lower(),
        "status":    dados["status"].lower(),
    }
    return jsonify(registros[novo_id]), 201


# GET /registros ─ Lista todos os registros
@app.route("/registros", methods=["GET"])
def listar_registros():
    return jsonify(list(registros.values())), 200


# GET /registros/<id> ─ Busca registro por ID
@app.route("/registros/<string:registro_id>", methods=["GET"])
def buscar_registro(registro_id):
    registro = registros.get(registro_id)
    if not registro:
        return jsonify({"erro": "Registro não encontrado."}), 404
    return jsonify(registro), 200


# PUT /registros/<id> ─ Atualiza um registro existente
@app.route("/registros/<string:registro_id>", methods=["PUT"])
def atualizar_registro(registro_id):
    registro = registros.get(registro_id)
    if not registro:
        return jsonify({"erro": "Registro não encontrado."}), 404

    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "Body JSON obrigatório."}), 400

    erros = validar_campos(dados, exigir_todos=False)
    if erros:
        return jsonify({"erros": erros}), 400

    # Unicidade de nome (ignorando o próprio registro)
    if "nome" in dados and nome_ja_existe(dados["nome"], ignorar_id=registro_id):
        return jsonify({"erro": "Já existe um registro com esse nome."}), 409

    # Aplica apenas os campos enviados
    if "nome"      in dados: registro["nome"]      = dados["nome"].strip()
    if "descricao" in dados: registro["descricao"] = dados["descricao"]
    if "categoria" in dados: registro["categoria"] = dados["categoria"].lower()
    if "status"    in dados: registro["status"]    = dados["status"].lower()

    return jsonify(registro), 200


# DELETE /registros/<id> ─ Remove um registro
@app.route("/registros/<string:registro_id>", methods=["DELETE"])
def excluir_registro(registro_id):
    if registro_id not in registros:
        return jsonify({"erro": "Registro não encontrado."}), 404
    del registros[registro_id]
    return jsonify({"mensagem": "Registro excluído com sucesso."}), 200


# ── Inicialização ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, port=5000)
