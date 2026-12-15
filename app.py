from flask import Flask, request
from flasgger import Swagger

from pathlib import Path
from db import init_app

# Criando a aplicação Flask, ou seja, nossa API
app = Flask(__name__)

# Criar uma pasta para salvar o banco de dados
Path(app.instance_path).mkdir(parents=True, exist_ok=True)
"..instance"
# Colocar o neme dessa pasta + arquivo de DB no config
app.config["DATABASE"] = Path(app.instance_path) / "chamados.sqlite"
# Iniciar nossa aplicação registrando o banco e dados
init_app(app)


# Configuração da documentação Swagger com os modelos (schemas) reutilizáveis
swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "version": "0.1",
        "description": "Projeto da Disciplina ADS0021"
    },
    "definitions": {
        "ChamadoInput": {
            "type": "object",
            "required": ["titulo", "descricao", "solicitante", "prioridade"],
            "properties": {
                "titulo": {
                    "type": "string",
                    "example": "Erro ao acessar o sistema"
                },
                "descricao": {
                    "type": "string",
                    "example": "Tela branca após efetuar login."
                },
                "solicitante": {
                    "type": "string",
                    "example": "Ana Souza"
                },
                "prioridade": {
                    "type": "string",
                    "example": "alta"
                },
                "status": {
                    "type": "string",
                    "example": "aberto"
                }
            }
        },
        "Chamado": {
            "type": "object",
            "properties": {
                "id": {
                    "type": "integer",
                    "example": 1
                },
                "titulo": {
                    "type": "string",
                    "example": "Erro ao acessar o sistema"
                },
                "descricao": {
                    "type": "string",
                    "example": "Tela branca após efetuar login."
                },
                "solicitante": {
                    "type": "string",
                    "example": "Ana Souza"
                },
                "prioridade": {
                    "type": "string",
                    "example": "alta"
                },
                "status": {
                    "type": "string",
                    "example": "aberto"
                }
            }
        },
        "Mensagem": {
            "type": "object",
            "properties": {
                "message": {
                    "type": "string",
                    "example": "Chamado não encontrado"
                }
            }
        }
    }
})

# Variáveis para salvar os dados do chamado (armazenamento temporário em memória)
chamados = []
proximo_id = 1


# --------------------
# Rotas
# --------------------

@app.get("/")
def inicio():
    """Verifica o status da API
    ---
    tags:
      - Status
    produces:
      - application/json
    responses:
      200:
        description: Confirma que a API está em execução
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API Funcionando
    """
    return {
        "mensagem": "API Funcionando"
    }, 200


@app.post("/chamados")
def create_chamado():
    """Cadastrar um novo chamado
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        description: Dados do chamado a ser cadastrado
        schema:
          $ref: '#/definitions/ChamadoInput'
    responses:
      201:
        description: Chamado criado com sucesso
        schema:
          type: object
          properties:
            message:
              type: string
              example: Chamado criado
            chamado:
              $ref: '#/definitions/Chamado'
    """
    global chamados
    global proximo_id

    chamado = request.get_json()
    chamado["id"] = proximo_id
    chamado.setdefault("status", "aberto")
    chamados.append(chamado)
    proximo_id += 1

    return {
        "message": "Chamado criado",
        "chamado": chamado
    }, 201


@app.get("/chamados")
def get_chamados():
    """Listar todos os chamados
    ---
    tags:
      - Chamados
    produces:
      - application/json
    responses:
      200:
        description: Lista de todos os chamados cadastrados
        schema:
          type: array
          items:
            $ref: '#/definitions/Chamado'
    """
    return chamados, 200


@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """Buscar um chamado pelo ID
    ---
    tags:
      - Chamados
    produces:
      - application/json
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado desejado
    responses:
      200:
        description: Chamado encontrado
        schema:
          $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado
        schema:
          $ref: '#/definitions/Mensagem'
    """
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"message": "Chamado não encontrado"}, 404


@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    """Atualizar um chamado existente pelo ID
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado a ser atualizado
      - in: body
        name: body
        required: true
        description: Novos dados do chamado
        schema:
          $ref: '#/definitions/ChamadoInput'
    responses:
      200:
        description: Chamado atualizado com sucesso
        schema:
          type: object
          properties:
            message:
              type: string
              example: Chamado editado
            chamado:
              $ref: '#/definitions/Chamado'
      404:
        description: Chamado não encontrado
        schema:
          $ref: '#/definitions/Mensagem'
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            dados = request.get_json()
            dados["id"] = chamado_id
            chamados[indice] = dados

            return {
                "message": "Chamado editado",
                "chamado": dados
            }, 200

    return {"message": "Chamado não encontrado"}, 404


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    """Remover um chamado pelo ID
    ---
    tags:
      - Chamados
    produces:
      - application/json
    parameters:
      - name: chamado_id
        in: path
        type: integer
        required: true
        description: ID do chamado a ser removido
    responses:
      204:
        description: Chamado removido com sucesso (sem corpo na resposta)
      404:
        description: Chamado não encontrado
        schema:
          $ref: '#/definitions/Mensagem'
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            chamados.pop(indice)
            return "", 204

    return {"message": "Chamado não encontrado"}, 404


if __name__ == "__main__":
    app.run(debug=True)