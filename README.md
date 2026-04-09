# CRUD — Registros

Sistema CRUD completo para a entidade **Registro**, com frontend em JavaScript e backend REST em Python/Flask.

---

## Estrutura do Projeto

```
ex10/
├── app.py          # Backend Flask (API REST)
├── index.html      # Frontend (formulário + tabela)
├── requirements.txt
└── README.md
```

---

## Como Rodar

### 1. Instale as dependências

```bash
pip install -r requirements.txt
```

### 2. Suba o servidor

```bash
python3 app.py
```

### 3. Acesse no navegador

```
http://127.0.0.1:5000
```

> O próprio Flask serve o `index.html`. Não é necessário nenhum segundo servidor.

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

| Método   | Rota                | Descrição                  |
|----------|---------------------|----------------------------|
| POST     | `/registros`        | Cria um novo registro      |
| GET      | `/registros`        | Lista todos os registros   |
| GET      | `/registros/{id}`   | Busca registro por ID      |
| PUT      | `/registros/{id}`   | Atualiza um registro       |
| DELETE   | `/registros/{id}`   | Remove um registro         |

---

## Validações

### Front-end (antes do envio)
- **nome**: obrigatório, mínimo 3 caracteres
- **descricao**: obrigatória
- **categoria**: deve ser selecionada
- **status**: deve estar marcado

Erros exibidos em vermelho abaixo de cada campo.

### Back-end (na API)
- **nome**: sem caracteres especiais (`< > " ' ; & / \ |`), único no sistema
- **descricao**: máximo de 500 caracteres
- **categoria**: deve ser uma de: `tecnologia`, `saude`, `educacao`, `financas`, `outros`
- **status**: deve ser `ativo` ou `inativo`
- Campos ausentes ou nulos são rejeitados
- Campos não permitidos são rejeitados

### Códigos HTTP retornados

| Código | Situação                          |
|--------|-----------------------------------|
| 200    | Sucesso (GET, PUT, DELETE)        |
| 201    | Registro criado (POST)            |
| 400    | Dados inválidos / campos ausentes |
| 404    | Registro não encontrado           |
| 409    | Conflito — nome já existe         |

---

## Observações

- Os dados são armazenados **em memória**. Ao reiniciar o servidor, os registros são perdidos.
- CORS habilitado para permitir requisições do frontend.