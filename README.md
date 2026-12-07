# Chamados-ADS

## Programação para Web

### Aluno

Antonio Matheus Rodrigues e Silva

### Objetivo do projeto

O projeto consiste no desenvolvimento de uma API web em Python utilizando **Flask** para um sistema de chamados de suporte técnico, onde os usuários podem abrir, consultar, atualizar e remover chamados. A API também conta com documentação interativa gerada automaticamente com **Flasgger (Swagger 2.0)**.

### Tecnologias utilizadas

* **Python 3**
* **Flask** — microframework web para criação das rotas da API
* **Flasgger** — geração da documentação interativa no padrão Swagger 2.0
* **uv** — gerenciador de pacotes e ambientes virtuais Python

### Como instalar as dependências com `uv`

1. Instale o `uv`:

   ```bash
   pip install uv
   ```

2. Sincronize as dependências travadas do projeto (`uv.lock`):

   ```bash
   uv sync --locked
   ```

3. Caso precise adicionar uma nova biblioteca ao projeto:

   ```bash
   uv add [biblioteca-desejada]
   ```

### Como executar a aplicação

Para executar localmente com o Flask:

```bash
flask run
```

Para executar localmente utilizando o `uv`:

```bash
uv run flask run
```

Para executar no **GitHub Codespaces** (expondo na porta `5000`):

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

> **Observação:** Os dados dos chamados são armazenados temporariamente em memória (lista em Python). Ao reiniciar o servidor, os registros são zerados.

### Documentação interativa (Flasgger / Swagger)

Com a aplicação em execução, os endereços da documentação são:

* **Swagger UI (interface interativa):** `http://127.0.0.1:5000/apidocs`
* **Especificação OpenAPI / Swagger JSON:** `http://127.0.0.1:5000/apispec_1.json`

*(No GitHub Codespaces, abra a porta `5000` na aba **Ports** e acrescente `/apidocs` ou `/apispec_1.json` ao final da URL gerada).*

Na interface do Swagger você pode:

* **Explorar as rotas agrupadas por tags:** `Status` e `Chamados`.
* **Visualizar os modelos de dados (Models / Definitions):** `ChamadoInput`, `Chamado` e `Mensagem`.
* **Inspecionar contratos da API:** parâmetros de rota (`chamado_id`), corpo das requisições (`application/json`) e códigos HTTP de retorno (`200`, `201`, `204` e `404`).
* **Testar os endpoints ao vivo:** clique sobre qualquer rota, selecione **Try it out**, ajuste os dados de exemplo se desejar e clique em **Execute**.

### Resumo das rotas da API

| Método | Rota | Descrição | Status HTTP |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Verifica se a API está em funcionamento | `200` |
| `POST` | `/chamados` | Cadastra um novo chamado | `201` |
| `GET` | `/chamados` | Lista todos os chamados cadastrados | `200` |
| `GET` | `/chamados/<int:chamado_id>` | Busca um chamado específico pelo ID | `200`, `404` |
| `PUT` | `/chamados/<int:chamado_id>` | Atualiza os dados de um chamado pelo ID | `200`, `404` |
| `DELETE` | `/chamados/<int:chamado_id>` | Remove um chamado pelo ID | `204`, `404` |

### Detalhamento das rotas e respostas esperadas

> Para que as rotas que recebem dados no corpo da requisição funcionem corretamente, o módulo `request` deve estar importado do Flask (`from flask import Flask, request`).

#### 1. Rota inicial (`GET /`)

Acessada pela raiz da aplicação para confirmar que o servidor está ativo.

* **Resposta (`200 OK`):**

  ```json
  {
    "mensagem": "API Funcionando"
  }
  ```

#### 2. Cadastrar chamado (`POST /chamados`)

Cria um novo chamado a partir do JSON enviado no corpo da requisição, atribui um `id` sequencial automaticamente e define `status` como `"aberto"` caso não seja informado.

* **Corpo da requisição (`ChamadoInput`):**

  ```json
  {
    "titulo": "Erro ao acessar o sistema",
    "descricao": "A tela fica branca após informar login e senha.",
    "solicitante": "Ana Souza",
    "prioridade": "alta",
    "status": "aberto"
  }
  ```

* **Resposta (`201 Created`):**

  ```json
  {
    "message": "Chamado criado",
    "chamado": {
      "id": 1,
      "titulo": "Erro ao acessar o sistema",
      "descricao": "A tela fica branca após informar login e senha.",
      "solicitante": "Ana Souza",
      "prioridade": "alta",
      "status": "aberto"
    }
  }
  ```

#### 3. Listar todos os chamados (`GET /chamados`)

Retorna todos os chamados cadastrados até o momento.

* **Resposta (`200 OK` — com chamados cadastrados):**

  ```json
  [
    {
      "id": 1,
      "titulo": "Erro ao acessar o sistema",
      "descricao": "A tela fica branca após informar login e senha.",
      "solicitante": "Ana Souza",
      "prioridade": "alta",
      "status": "aberto"
    },
    {
      "id": 2,
      "titulo": "Impressora sem conexão",
      "descricao": "A impressora do setor financeiro não aparece na rede.",
      "solicitante": "Carlos Lima",
      "prioridade": "media",
      "status": "aberto"
    }
  ]
  ```

* **Resposta (`200 OK` — nenhum chamado cadastrado):**

  ```json
  []
  ```

#### 4. Buscar chamado por ID (`GET /chamados/<int:chamado_id>`)

Retorna os dados do chamado correspondente ao `chamado_id` informado na URL.

* **Resposta (`200 OK`):**

  ```json
  {
    "id": 1,
    "titulo": "Erro ao acessar o sistema",
    "descricao": "A tela fica branca após informar login e senha.",
    "solicitante": "Ana Souza",
    "prioridade": "alta",
    "status": "aberto"
  }
  ```

* **Resposta (`404 Not Found`):**

  ```json
  {
    "message": "Chamado não encontrado"
  }
  ```

#### 5. Atualizar chamado (`PUT /chamados/<int:chamado_id>`)

Atualiza as informações do chamado correspondente ao `chamado_id` informado na URL.

* **Corpo da requisição (`ChamadoInput`):**

  ```json
  {
    "titulo": "Erro ao acessar o sistema",
    "descricao": "Problema resolvido após limpeza do cache do navegador.",
    "solicitante": "Ana Souza",
    "prioridade": "alta",
    "status": "resolvido"
  }
  ```

* **Resposta (`200 OK`):**

  ```json
  {
    "message": "Chamado editado",
    "chamado": {
      "id": 1,
      "titulo": "Erro ao acessar o sistema",
      "descricao": "Problema resolvido após limpeza do cache do navegador.",
      "solicitante": "Ana Souza",
      "prioridade": "alta",
      "status": "resolvido"
    }
  }
  ```

* **Resposta (`404 Not Found`):**

  ```json
  {
    "message": "Chamado não encontrado"
  }
  ```

#### 6. Remover chamado (`DELETE /chamados/<int:chamado_id>`)

Exclui o chamado correspondente ao `chamado_id` informado na URL.

* **Resposta (`204 No Content`):** sem corpo na resposta.
* **Resposta (`404 Not Found`):**

  ```json
  {
    "message": "Chamado não encontrado"
  }
  ```

### Testes Manuais

O roteiro completo de testes manuais do CRUD executados via Swagger UI e seus respectivos resultados estão documentados no arquivo [`TESTES.md`](./TESTES.md).