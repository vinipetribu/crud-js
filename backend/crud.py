from database import registros
from models import Registro


def criar(dados):
    registro = Registro(**dados)
    registros[registro.id] = registro
    return registro.to_dict()


def listar():
    return [r.to_dict() for r in registros.values()]


def buscar(registro_id):
    registro = registros.get(registro_id)
    return registro.to_dict() if registro else None


def atualizar(registro_id, dados):
    registro = registros.get(registro_id)
    if not registro:
        return None
    if "nome"      in dados: registro.nome      = dados["nome"].strip()
    if "descricao" in dados: registro.descricao = dados["descricao"]
    if "categoria" in dados: registro.categoria = dados["categoria"].lower()
    if "status"    in dados: registro.status    = dados["status"].lower()
    return registro.to_dict()


def excluir(registro_id):
    if registro_id not in registros:
        return False
    del registros[registro_id]
    return True


def nome_ja_existe(nome, ignorar_id=None):
    for rid, reg in registros.items():
        if rid != ignorar_id and reg.nome.lower() == nome.lower():
            return True
    return False
