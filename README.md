# Chamados-ADS

## Programação para Web

### Aluno:
Antonio Matheus Rodrigues e Silva

### Objetivo do projeto.
O projeto consiste no desenvolvimento de uma API web em Python utilizando Flask para um sistema de chamados, onde os usuários irão abrir chamados de suporte técnico.

### Como instalar as dependências com uv sync --locked.
Para instalar o UV
```bash
    pip install uv
```

Após a instalaçao do UV ser concluída, você pode realizar as instação através do comando:
```bash
    uv add [biblioteca-desejada]
```


### Como executar a aplicação.

Para executar a aplicação, é muito simples:
```bash
    flask run
```

ou através do UV, que fica:
```bash
    uv run flasck run
```

e para exectar no codespace, utilize o comando:
```bash
    uv run flask --app app run --host=0.0.0.0 --port=5000
```
### Como acessar as rotas da API e qual resposta esperar de cada uma delas.

Para que as rotas de API funcionem corretamente, é necessário adicionar aos imports o *request* da biblioteca do Flask

#### A rota inicial 
É acessada através da página raís, ou seja 

```html
    /
```
A resposta esperada para essa rota é:
```json
    {
        "messagem": "API Funcionando"
    }
```

#### A rota de cadastro de chamado
É uma rota do tipo *POST* e é acessada através da URL: 

```html
    /chamados
```
O corpo de resposta para essa rota deve ser:
```json
    {
        "chamado": {
            "id": x,
            "descricao": "descrição enviada",
            "prioridade": "tipo de prioridade",
            "solicitante": "nome do usuário que solicitou o chamado",
            "status": "status do chamado",
            "titulo": "Título"
        },
        "message": "Chamado criado"
    }
```
Acompanhado do *status code* 201.

#### A rota de Busca de cadastros
É uma rota do tipo *GET* e é acessada através da URL: 

```html
    /chamados
```
O corpo de resposta para essa rota deve ser:
```json
    [
        {
            "id": *O id referente ao chamado*,
            "titulo": *O título do chamado*,
            "descricao": *A descrição do chamado*,
            "solicitante": *O nome do(a) solicitante*,
            "prioridade": *O tipo de prioridade*,
            "status": *O status em que o chamado se encontra*
        },
        {
            "id": *O id referente ao chamado*,
            "titulo": *O título do chamado*,
            "descricao": *A descrição do chamado*,
            "solicitante": *O nome do(a) solicitante*,
            "prioridade": *O tipo de prioridade*,
            "status": *O status em que o chamado se encontra*
        }
    ]
```
acompanhadas do *status code* 200

ou

```json
    []
```
Um *array* vazio, caso nenhum chama tenha sido cadastrado ainda, acompanhada do *status code* 200.

#### A rota de Busca por chamado específico
É uma rota do tipo *GET* e é acessada através da URL: 

```html
    /chamados/[chamado_id]
```
O corpo de resposta para essa rota deve ser:
```json
    {
        "id": *chamado_id*,
        "titulo": *O título do chamado*,
        "descricao": *A descrição do chamado*,
        "solicitante": *O nome do(a) solicitante*,
        "prioridade": *O tipo de prioridade*,
        "status": *O status em que o chamado se encontra*
    }
```
Acompanhado do *status code* 200.

ou

```json
    {
        "mensagem": "Chamado não encontrado"
    }
```
Acompanhadas do *status code* 404.

#### A rota de atualização chamado
É uma rota do tipo *PUT* e é acessada através da URL: 

```html
    /chamados/[chamado_id]
```
O corpo de resposta para essa rota deve ser:
```json
    {
        "chamado": {
            "descricao": "descricao atualizado",
            "id": x,
            "prioridade": "prioridade atualizado",
            "solicitante": "solicitante atualizado",
            "status": "status atualizado",
            "titulo": "titulo atualizado"
        },
        "message": "Chamado editado"
    }
```
Acompanhado do *status code* 200.

ou

```json
    {
        "mensagem": "Chamado não encontrado"
    }
```
Acompanhadas do *status code* 404.


#### A rota de deleção do chamado
É uma rota do tipo *DELETE* e é acessada através da URL: 

```html
    /chamados/[chamado_id]
```
O corpo de resposta para essa rota deve ser:
```json
    {
        "message": "Chamado removido com sucesso"
    }
```
Acompanhado do *status code* 200.

ou

```json
    {
        "mensagem": "Chamado não encontrado"
    }
```
Acompanhadas do *status code* 404.