import re

CATEGORIAS_VALIDAS = {"tecnologia", "saude", "educacao", "financas", "outros"}
STATUS_VALIDOS     = {"ativo", "inativo"}
CAMPOS_PERMITIDOS  = {"nome", "descricao", "categoria", "status"}


def tem_char_especial(texto):
    return bool(re.search(r'[<>"\';&/\\|]', texto))


def validar_registro(dados, exigir_todos=True):
    erros = []

    # Campos não permitidos
    extras = set(dados.keys()) - CAMPOS_PERMITIDOS
    if extras:
        erros.append(f"Campos não permitidos: {', '.join(extras)}")

    # Campos obrigatórios (POST)
    if exigir_todos:
        for campo in CAMPOS_PERMITIDOS:
            if campo not in dados or dados[campo] is None or dados[campo] == "":
                erros.append(f"Campo obrigatório ausente: {campo}")

    nome = dados.get("nome")
    if nome is not None:
        if len(nome.strip()) < 3:
            erros.append("nome deve ter no mínimo 3 caracteres.")
        if tem_char_especial(nome):
            erros.append("nome contém caracteres especiais proibidos.")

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
