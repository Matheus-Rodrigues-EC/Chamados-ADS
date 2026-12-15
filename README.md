# Chamados-ADS

## Programação para Web — ADS0021

**Aluno:** Antonio Matheus Rodrigues e Silva

API REST para gerenciamento de chamados de suporte técnico, desenvolvida com Python, Flask, SQLite e Flasgger (Swagger 2.0). Permite cadastrar, consultar, atualizar e excluir chamados com persistência local e validação de entrada.

## Requisitos e instalação

- Git;
- Python 3.14 ou superior (pode ser instalado pelo uv);
- uv, gerenciador de dependências e ambientes virtuais.

O SQLite é parte da biblioteca padrão do Python; não é necessário instalar um servidor de banco de dados.

Caso ainda não tenha uv, consulte [a instalação oficial](https://docs.astral.sh/uv/getting-started/installation/) ou execute `python -m pip install uv` se já tiver Python e pip. Reabra o terminal se necessário e confira `uv --version`.

```bash
git clone https://github.com/Matheus-Rodrigues-EC/Chamados-ADS.git
cd Chamados-ADS
uv sync --locked
```

Se precisar instalar Python explicitamente, execute `uv python install 3.14` antes de `uv sync --locked`. Não é necessário ativar o ambiente virtual ao utilizar `uv run`.

## Inicialização do banco

```bash
uv run flask --app app init-db
```

O comando cria `instance/chamados.sqlite`, caso não exista, e executa `schema.sql`. A instrução `CREATE TABLE IF NOT EXISTS` preserva tabelas e registros existentes: repetir a inicialização não apaga dados. Não se trata de uma ferramenta de migração de schemas antigos.

A pasta `instance/` está no `.gitignore` e não deve ser versionada. O código Python e o `schema.sql` fazem parte do repositório.

## Executar a API

```bash
uv run flask --app app run
```

Para desenvolvimento local com recarregamento automático:

```bash
uv run flask --app app run --debug
```

No GitHub Codespaces, use `uv run flask --app app run --host=0.0.0.0 --port=5000` e abra a porta 5000 na aba Ports, mantendo-a privada durante os testes.

## Documentação Swagger

| Recurso | Endereço |
|---|---|
| API | http://127.0.0.1:5000/ |
| Swagger UI | http://127.0.0.1:5000/apidocs/ |
| Especificação Swagger JSON | http://127.0.0.1:5000/apispec_1.json |

Os schemas de entrada `Cadastro` e `Atualizacao` devem representar as regras abaixo, com `required`, `type: string`, `minLength: 1`, `additionalProperties: false` e `enum` para prioridade e status. O padrão `\S` complementa `minLength` para representar a rejeição de textos compostos exclusivamente por espaços. As rotas POST e PUT documentam HTTP 400; GET por ID, PUT e DELETE documentam HTTP 404. A validação efetiva ocorre no servidor, em `validacao_dados.py`.

## Regras de validação

| Campo | POST `/chamados` | PUT `/chamados/{id}` |
|---|---|---|
| `titulo` | Obrigatório | Obrigatório |
| `descricao` | Obrigatório | Obrigatório |
| `solicitante` | Obrigatório | Obrigatório |
| `prioridade` | Obrigatório | Obrigatório |
| `status` | Proibido | Obrigatório |
| `id` | Proibido no corpo | Proibido no corpo (informar na URL) |

Todos os campos permitidos são textos não nulos e não vazios. Campos extras, tipos incorretos e textos contendo somente espaços são recusados. O banco gera o ID e define o status inicial como `aberto`.

| Campo | Valores aceitos |
|---|---|
| `prioridade` | `baixa`, `media`, `alta` |
| `status` | `aberto`, `em_andamento`, `fechado` |

A grafia deve ser exata: `Alta`, `urgente` e `resolvido`, por exemplo, não são aceitos. Não há restrição de transições entre status válidos.

## Endpoints

| Método | Endpoint | Descrição | HTTP |
|---|---|---|---|
| GET | `/` | Verificar funcionamento | 200 |
| POST | `/chamados` | Cadastrar chamado | 201, 400 |
| GET | `/chamados` | Listar chamados | 200 |
| GET | `/chamados/{id}` | Consultar por ID | 200, 404 |
| PUT | `/chamados/{id}` | Atualizar chamado | 200, 400, 404 |
| DELETE | `/chamados/{id}` | Excluir chamado | 204, 404 |

## Exemplos de requisições

Envie `Content-Type: application/json` no POST e PUT. No Swagger, selecione a rota, clique em **Try it out**, preencha o JSON e clique em **Execute**.

### Cadastro — POST /chamados

```json
{
  "titulo": "Erro ao acessar o sistema",
  "descricao": "Tela branca após efetuar login.",
  "solicitante": "Ana Souza",
  "prioridade": "alta"
}
```

Resposta esperada — HTTP 201:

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

### Atualização — PUT /chamados/1

Substitua `1` pelo ID retornado no cadastro.

```json
{
  "titulo": "Erro ao acessar o sistema",
  "descricao": "Problema solucionado após limpeza do cache.",
  "solicitante": "Ana Souza",
  "prioridade": "baixa",
  "status": "fechado"
}
```

Resposta esperada — HTTP 200:

```json
{
  "message": "Chamado editado",
  "chamado": {
    "id": 1,
    "titulo": "Erro ao acessar o sistema",
    "descricao": "Problema solucionado após limpeza do cache.",
    "solicitante": "Ana Souza",
    "prioridade": "baixa",
    "status": "fechado"
  }
}
```

### Dados inválidos — HTTP 400

Exemplo de POST sem título e com prioridade inválida:

```json
{
  "descricao": "Falha no login",
  "solicitante": "Ana Souza",
  "prioridade": "urgente"
}
```

Resposta esperada:

```json
{
  "message": "Dados inválidos.",
  "errors": {
    "titulo": "Campo obrigatório.",
    "prioridade": "Use um dos seguintes valores: baixa, media, alta."
  }
}
```

### Chamado inexistente — HTTP 404

GET, PUT e DELETE por ID inexistente retornam:

```json
{
  "message": "Chamado não encontrado"
}
```

### Exclusão — HTTP 204

Uma exclusão válida retorna 204 sem corpo. Uma operação recusada não deve modificar o banco.

## Estrutura do projeto

```text
Chamados-ADS/
├── app.py
├── db.py
├── validacao_dados.py
├── schema.sql
├── src/
├── instance/             # gerada localmente, ignorada pelo Git
│   └── chamados.sqlite
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
├── README.md
├── TESTES.md
└── LICENSE
```

## Testes manuais

O roteiro e os resultados registrados estão em [TESTES.md](./TESTES.md). Execute as requisições via Swagger UI, Postman ou outro cliente HTTP em um banco separado para testes. Compare as consultas antes e depois de operações recusadas para confirmar a ausência de alterações.

Para verificar a persistência, cadastre um chamado, encerre a API, execute novamente `uv run flask --app app init-db`, reinicie a API e consulte o ID cadastrado. O registro deve permanecer disponível.

## Licença

MIT, conforme [LICENSE](./LICENSE).
