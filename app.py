from flask import Flask, request

app = Flask(__name__)

"""Variáveis para salvar os dados do chamado == TEMPORARIO"""

chamados = []
proximo_id = 1

"""
Rotas
"""

@app.get("/")
def inicio():
    """Rota inicial da aplicação"""
    return {
        "messagem": "API Funcionando"
    }

@app.post("/chamados")
def create_chamado():
    """Salva o chamado"""

    # Declara as variáveis globais
    global chamados
    global proximo_id

    # Obtem conteúdo enviado via Post  -> Lembrar de importar o request
    chamado = request.get_json()
    # Adiciona um Id ao chamado
    chamado["id"] = proximo_id
    # Adiciona o nmovo chamado à lista de chamados
    chamados.append(chamado)
    # Incrementa para o próximo id.
    proximo_id += 1

    return {
        "message": "Chamado criado",
        "chamado": chamado
    }, 201


@app.get("/chamados")
def get_chamados():
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    """Retorna um chamado que possui id == chamado_id"""
    #global chamados
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200
        
    return {"message": "Chamado não encontrado"}, 404


@app.put("/chamados/<int:chamado_id>")
def update_chamado(chamado_id):
    # 1 - localizar o chamado que o usuário deseja editar
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == chamado_id:
            # 2- Obter os dados o cliente
            dados = request.get_json()

            # 3 - Atualizar as onformçaões 
            dados["id"] = chamado_id
            chamados[indice] = dados

            # 4 - retornar o resultado apara o cliente
            return {
                "message": "Chamado editado",
                "chamado": dados
            }, 200

    return {"message": "Chamado não encontrado"}, 404


@app.delete("/chamados/<int:chamado_id>")
def delete_chamado(chamado_id):
    # 1 Localizar chamado que o usuáro/cliente quer excluir
    for indice, chamado in enumerate(chamados):
        if chamado['id'] == chamado_id:
        # 2 - Excluir o chamado da lista
            chamados.pop(indice)
            return {
                "message": "Chamado removido com sucesso"
            }, 200

    return {"message": "chamado não encontrado"}, 404