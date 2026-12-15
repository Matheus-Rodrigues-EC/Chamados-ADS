CAMPOS_CADASTRO = ["titulo", "descricao", "solicitante", "prioridade"]
CAMPOS_ATUALIZACAO = CAMPOS_CADASTRO + ["status"]

def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return {"corpo"}, 
    erros = {}
    for campo in campos:
        # 1 -  Verificar se o campo foi preenchido
        if campo not in dados:
            erros ["campo"] = "Campo obrigatório"
        else:
            # 2 - Verofocar se o campo é None
            valor = dados.get(campo)
            if valor is None:
                erros ["campo"] = "O valor não pode ser nulo"
            # 3 - Verificar se o campo é de tipo diferente
            elif not isinstance(valor, str):
                erros ["campo"] = "O campo deve ser do tipo string"
            # 4 - Verificar se o campo é uma string vazia
            elif not valor.strip():
                erros ["campo"] = "O campo não pode ser vazio"

    # 5 -  Campos não permitidos
    for campo in dados:
        if campo not in campos:
            erros ["campo"] = "Campo não permitido nesta operação"
    
    return erros