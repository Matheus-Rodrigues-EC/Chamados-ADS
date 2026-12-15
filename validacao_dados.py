# Campos obrigatórios por operação
CAMPOS_CADASTRO = ["titulo", "descricao", "solicitante", "prioridade"]
CAMPOS_ATUALIZACAO = CAMPOS_CADASTRO + ["status"]

# Prioridades permitidas
PRIORIDADES = ["baixa", "media", "alta"]

# Status permitidos
STATUS = ["aberto", "em_andamento", "fechado"]


def validar_dados(dados, campos):
    # Verificar se o corpo da requisição é um objeto JSON
    if not isinstance(dados, dict):
        return {"corpo": "O corpo da requisição deve ser um objeto JSON."}

    erros = {}

    for campo in campos:
        # 1 - Verificar se o campo obrigatório foi enviado
        if campo not in dados:
            erros[campo] = "Campo obrigatório."

        else:
            valor = dados.get(campo)

            # 2 - Verificar se o campo é nulo
            if valor is None:
                erros[campo] = "O valor não pode ser nulo."

            # 3 - Verificar se o campo é do tipo string
            elif not isinstance(valor, str):
                erros[campo] = "O campo deve ser do tipo string."

            # 4 - Verificar se o campo está vazio
            elif not valor.strip():
                erros[campo] = "O campo não pode ser vazio."

    # 5 - Verificar campos não permitidos na operação
    for campo in dados:
        if campo not in campos:
            erros[campo] = "Campo não permitido nesta operação."

    # 6 - Verificar se a prioridade é válida
    if (
        "prioridade" in campos
        and "prioridade" in dados
        and "prioridade" not in erros
        and dados["prioridade"] not in PRIORIDADES
    ):
        erros["prioridade"] = (
            f"Use um dos seguintes valores: {', '.join(PRIORIDADES)}."
        )

    # 7 - Verificar se o status é válido
    if (
        "status" in campos
        and "status" in dados
        and "status" not in erros
        and dados["status"] not in STATUS
    ):
        erros["status"] = (
            f"Use um dos seguintes valores: {', '.join(STATUS)}."
        )

    return erros