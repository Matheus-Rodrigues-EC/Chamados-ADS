# Chamados-ADS

## Programação para Web — ADS0021

**Aluno:** Antonio Matheus Rodrigues e Silva

## Sobre o projeto

O Chamados-ADS é uma API REST desenvolvida em Python utilizando o framework Flask, destinada ao gerenciamento de chamados de suporte técnico.

A aplicação permite cadastrar, consultar, atualizar e excluir chamados, utilizando o SQLite para armazenamento persistente dos dados e o Swagger para documentação e testes interativos dos endpoints.

## Tecnologias utilizadas

- **Python 3.14:** linguagem de programação.
- **Flask:** framework para desenvolvimento da API REST.
- **SQLite:** banco de dados relacional local.
- **Flasgger:** geração da documentação Swagger 2.0.
- **uv:** gerenciamento de dependências e ambientes virtuais.
- **Git e GitHub:** controle de versão do projeto.

## Requisitos

Para executar o projeto, é necessário possuir:

- Git;
- Python 3.14 ou superior, que também pode ser instalado pelo uv;
- Gerenciador de dependências uv.

Não é necessário instalar um servidor de banco de dados, pois o SQLite está disponível na biblioteca padrão do Python.

## 1. Instalação do uv

Caso ainda não possua o uv instalado, execute:

```bash
python -m pip install uv
```

Verifique se a instalação foi concluída corretamente:

```bash
uv --version
```

A documentação oficial de instalação está disponível em:

https://docs.astral.sh/uv/getting-started/installation/

## 2. Clonando o repositório

```bash
git clone https://github.com/Matheus-Rodrigues-EC/Chamados-ADS.git
```

Acesse o diretório do projeto:

```bash
cd Chamados-ADS
```

## 3. Instalação das dependências

Caso seja necessário instalar a versão do Python exigida pelo projeto:

```bash
uv python install 3.14
```

Sincronize as dependências:

```bash
uv sync --locked
```

Esse comando cria o ambiente virtual `.venv` e instala as dependências definidas no `pyproject.toml`, respeitando as versões registradas no `uv.lock`.

Não é necessário ativar manualmente o ambiente virtual ao utilizar `uv run`.

## 4. Inicialização do banco de dados

Na raiz do projeto, execute:

```bash
uv run flask --app app init-db
```

Esse comando é responsável por:

- Criar o diretório `instance/`, caso não exista;
- Criar o arquivo `chamados.sqlite`;
- Executar as instruções SQL presentes no `schema.sql`;
- Criar a tabela de chamados, caso ainda não exista.

O banco será armazenado em:

```text
instance/chamados.sqlite
```

A inicialização do banco é idempotente, ou seja, pode ser executada diversas vezes sem excluir os registros existentes.

Isso é garantido pela utilização da instrução `CREATE TABLE IF NOT EXISTS` no arquivo `schema.sql`.

A pasta `instance/` está incluída no `.gitignore`, impedindo que o banco de dados local seja versionado.

## 5. Executando a API

Após a inicialização do banco, execute:

```bash
uv run flask --app app run
```

Para executar em modo de desenvolvimento, com recarregamento automático:

```bash
uv run flask --app app run --debug
```

A API estará disponível em:

```text
http://127.0.0.1:5000/
```

Para execução no GitHub Codespaces:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## 6. Documentação Swagger

A documentação interativa estará disponível nos seguintes endereços:

| Recurso | Endereço |
|---|---|
| API | http://127.0.0.1:5000/ |
| Swagger UI | http://127.0.0.1:5000/apidocs/ |
| Especificação Swagger JSON | http://127.0.0.1:5000/apispec_1.json |

Por meio do Swagger, é possível visualizar os endpoints disponíveis, consultar os modelos de dados e realizar requisições diretamente pelo navegador.

## 7. Endpoints disponíveis

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/` | Verificar o funcionamento da API |
| POST | `/chamados` | Cadastrar um chamado |
| GET | `/chamados` | Listar todos os chamados |
| GET | `/chamados/{id}` | Consultar um chamado |
| PUT | `/chamados/{id}` | Atualizar um chamado |
| DELETE | `/chamados/{id}` | Excluir um chamado |

## 8. Exemplos de requisições

As requisições de cadastro e atualização devem utilizar o cabeçalho:

```text
Content-Type: application/json
```

### Cadastrar um chamado

**POST /chamados**

Corpo da requisição:

```json
{
    "titulo": "Erro ao acessar o sistema",
    "descricao": "Tela branca após efetuar login.",
    "solicitante": "Ana Souza",
    "prioridade": "alta"
}
```

Resposta esperada — HTTP 201 Created:

```json
{
    "message": "Chamado criado",
    "chamado": {
        "id": 1,
        "titulo": "Erro ao acessar o sistema",
        "descricao": "Tela branca após efetuar login.",
        "solicitante": "Ana Souza",
        "prioridade": "alta",
        "status": "aberto"
    }
}
```

O identificador é gerado automaticamente pelo banco de dados.

### Atualizar um chamado

**PUT /chamados/1**

Substitua o identificador pelo ID retornado no cadastro.

Corpo da requisição:

```json
{
    "titulo": "Erro ao acessar o sistema",
    "descricao": "Problema solucionado após limpeza do cache.",
    "solicitante": "Ana Souza",
    "prioridade": "baixa"
}
```

Resposta esperada — HTTP 200 OK:

```json
{
    "message": "Chamado editado",
    "chamado": {
        "id": 1,
        "titulo": "Erro ao acessar o sistema",
        "descricao": "Problema solucionado após limpeza do cache.",
        "solicitante": "Ana Souza",
        "prioridade": "baixa"
    }
}
```

### Consultar todos os chamados

**GET /chamados**

Retorna uma lista contendo todos os chamados cadastrados no banco de dados.

### Excluir um chamado

**DELETE /chamados/1**

Resposta esperada: HTTP 204 No Content.

Caso o chamado não exista, a API retornará HTTP 404 Not Found.

## 9. Estrutura do projeto

```text
Chamados-ADS/
├── instance/
│   └── chamados.sqlite
├── src/
├── .gitignore
├── .python-version
├── app.py
├── db.py
├── schema.sql
├── pyproject.toml
├── uv.lock
├── README.md
├── TESTES.md
└── LICENSE
```

O diretório `instance/` e o arquivo do banco de dados são gerados localmente durante a configuração da aplicação.

## 10. Persistência dos dados

Diferentemente do armazenamento temporário em memória, os chamados são armazenados permanentemente no SQLite.

Para verificar a persistência:

1. Inicialize o banco de dados.
2. Execute a API.
3. Cadastre um chamado pelo Swagger e anote seu ID.
4. Encerre a API.
5. Execute novamente o comando de inicialização do banco.
6. Reinicie a API.
7. Consulte o chamado utilizando seu ID.

O registro deverá continuar disponível após a reinicialização.

## 11. Testes

O registro histórico dos testes manuais realizados no projeto está disponível no arquivo [TESTES.md](./TESTES.md).

Os endpoints também podem ser testados utilizando o Swagger UI, Postman ou outras ferramentas de requisições HTTP.

## Licença

Este projeto está distribuído sob a licença MIT, conforme descrito no arquivo [LICENSE](./LICENSE).