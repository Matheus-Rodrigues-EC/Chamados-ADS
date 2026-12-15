from flask import Flask, request, jsonify
from flasgger import Swagger

from pathlib import Path
from db import init_app, get_db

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

def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return "Envie um objeto JSON"
    for campo in campos:
        valor = dados.get(campo)
        # if valor is None:
        #     return ("O campo {campo} precisa ser enviado")
        if not isinstance(valor, str) or not valor.strip():
            return f"O campo {campo} está vazio. Por Favor, preencha"
    return None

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

    dados = request.get_json()

    #validar os dados
    erro = validar_dados(dados, ["titulo", "descricao", "solicitante", "prioridade"])

    if erro:
        return {"mensagem": erro}, 400

    #salvar no bancode dados
    db = get_db()

    with db:
        cursor = db.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade)"
            "VALUES (?, ?, ?, ?)",
            (dados["titulo"].strip(), dados["descricao"].strip(), dados["solicitante"].strip(), dados["prioridade"].strip())
        )

    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (cursor.lastrowid,)).fetchone()

    return {
        "message": "Chamado criado",
        "chamado": dict(chamado)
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

    db = get_db()
    chamados = db.execute("SELECT * FROM chamados").fetchall()
    
    return [dict(chamado) for chamado in chamados], 200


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
    
    db = get_db()
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()

    if chamado:
        return dict(chamado), 200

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
   
    db = get_db()

    chamado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,)
    ).fetchone()

    if chamado is None:
        return {"message": "Chamado não encontrado"}, 404

    dados = request.get_json(silent=True)

    campos = [
        "titulo",
        "descricao",
        "solicitante",
        "prioridade"
    ]

    if isinstance(dados, dict) and "status" in dados:
        campos.append("status")

    erro = validar_dados(dados, campos)

    if erro:
        return {"mensagem": erro}, 400

    with db:
        db.execute(
            """
            UPDATE chamados
            SET titulo = ?,
                descricao = ?,
                solicitante = ?,
                prioridade = ?,
                status = ?
            WHERE id = ?
            """,
            (
                dados["titulo"],
                dados["descricao"],
                dados["solicitante"],
                dados["prioridade"],
                dados.get("status", chamado["status"]),
                chamado_id
            )
        )

    chamado_atualizado = db.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (chamado_id,)
    ).fetchone()

    return {
        "message": "Chamado editado",
        "chamado": dict(chamado_atualizado)
    }, 200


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
    
    db = get_db()
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id,)).fetchone()

    if not chamado:
        return {"message": "Chamado não encontrado"}, 404

    db.execute("DELETE FROM chamados WHERE id = ?", (chamado_id,))
    db.commit()

    return "", 204


if __name__ == "__main__":
    app.run(debug=True)