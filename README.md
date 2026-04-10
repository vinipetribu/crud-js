# CRUD — Registros

Sistema CRUD completo para a entidade **Registro**, com frontend em JavaScript e backend REST em Python/Flask.

---

## Estrutura do Projeto

```
crud-js/
├── backend/
│   ├── main.py          # Rotas Flask (endpoints REST)
│   ├── crud.py          # Operações CRUD
│   ├── models.py        # Entidade Registro
│   ├── schemas.py       # Validações do backend
│   ├── database.py      # Armazenamento em memória
│   └── requirements.txt
└── frontend/
    ├── index.html       # Estrutura HTML
    ├── script.js        # Lógica JavaScript
    └── style.css        # Estilos
```

---

## Como Rodar

### 1. Instale as dependências

```bash
cd backend
pip install -r requirements.txt
```

### 2. Suba o servidor

```bash
python3 main.py
```

### 3. Acesse no navegador

```
http://127.0.0.1:5000
```

---

## Entidade: Registro

| Campo      | Tipo   | Representação no Front |
|------------|--------|------------------------|
| nome       | String | Input de texto         |
| descricao  | String | Textarea               |
| categoria  | String | Select                 |
| status     | String | Radio button           |

---

## Endpoints REST

| Método | Rota                | Descrição                |
|--------|---------------------|--------------------------|
| POST   | `/registros`        | Cria um novo registro    |
| GET    | `/registros`        | Lista todos os registros |
| GET    | `/registros/{id}`   | Busca registro por ID    |
| PUT    | `/registros/{id}`   | Atualiza um registro     |
| DELETE | `/registros/{id}`   | Remove um registro       |

---

## Validações

### Front-end
- **nome**: obrigatório, mínimo 3 caracteres
- **descricao**: obrigatória
- **categoria**: deve ser selecionada
- **status**: deve estar marcado

### Back-end
- **nome**: sem caracteres especiais, único no sistema
- **descricao**: máximo 500 caracteres
- **categoria**: `tecnologia`, `saude`, `educacao`, `financas` ou `outros`
- **status**: `ativo` ou `inativo`

### Códigos HTTP

| Código | Situação                          |
|--------|-----------------------------------|
| 200    | Sucesso                           |
| 201    | Registro criado                   |
| 400    | Dados inválidos                   |
| 404    | Registro não encontrado           |
| 409    | Nome já existe                    |

---

## Observações

- Dados armazenados **em memória** (sem banco de dados). Reiniciar o servidor apaga os registros.
- CORS habilitado para permitir requisições do frontend.
