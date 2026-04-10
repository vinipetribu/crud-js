import uuid

class Registro:
    def __init__(self, nome, descricao, categoria, status):
        self.id        = str(uuid.uuid4())
        self.nome      = nome.strip()
        self.descricao = descricao
        self.categoria = categoria.lower()
        self.status    = status.lower()

    def to_dict(self):
        return {
            "id":        self.id,
            "nome":      self.nome,
            "descricao": self.descricao,
            "categoria": self.categoria,
            "status":    self.status,
        }
