# Registro de Testes Manuais do CRUD

**Aluno:** Antonio Matheus Rodrigues e Silva  
**Ambiente:** Swagger UI (`http://127.0.0.1:5000/apidocs`) com servidor Flask recém-iniciado (lista em memória vazia).

---

## Passo 1 — Listar sem registros
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status `200` e array vazio (`[]`).
* **Status e resultado observados:** Status `200 OK`, corpo:
  ```json
  []
  ```
* **Resultado:** Sucesso

---

## Passo 2 — Cadastrar dois chamados diferentes
* **Operação executada:** `POST /chamados` (duas requisições)
* **JSON enviado (Chamado 1):**
  ```json
  {
    "titulo": "Erro ao acessar o sistema",
    "descricao": "Tela branca após informar login e senha.",
    "solicitante": "Ana Souza",
    "prioridade": "alta",
    "status": "aberto"
  }
  ```
* **JSON enviado (Chamado 2):**
  ```json
  {
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do setor financeiro não aparece na rede.",
    "solicitante": "Carlos Lima",
    "prioridade": "media",
    "status": "aberto"
  }
  ```
* **Resultado esperado:** Status `201` em ambos, com IDs distintos e `status` inicial `"aberto"`.
* **Status e resultado observados:**
  * Chamado 1: Status `201 Created`, retornou `id: 1` e `status: "aberto"`.
  * Chamado 2: Status `201 Created`, retornou `id: 2` e `status: "aberto"`.
* **Resultado:** Sucesso

---

## Passo 3 — Listar os chamados
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status `200` com os dois registros cadastrados.
* **Status e resultado observados:** Status `200 OK`, retornou array contendo os chamados de `id: 1` e `id: 2`.
* **Resultado:** Sucesso

---

## Passo 4 — Consultar cada chamado pelo ID
* **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
* **Resultado esperado:** Status `200` e os dados correspondentes a cada ID.
* **Status e resultado observados:**
  * `GET /chamados/1`: Status `200 OK`, retornou os dados do chamado da solicitante `"Ana Souza"`.
  * `GET /chamados/2`: Status `200 OK`, retornou os dados do chamado do solicitante `"Carlos Lima"`.
* **Resultado:** Sucesso

---

## Passo 5 — Atualizar o primeiro chamado
* **Operação executada:** `PUT /chamados/1`
* **JSON enviado:**
  ```json
  {
    "titulo": "Erro ao acessar o sistema",
    "descricao": "Problema resolvido após limpeza de cache do navegador.",
    "solicitante": "Ana Souza",
    "prioridade": "alta",
    "status": "resolvido"
  }
  ```
* **Resultado esperado:** Status `200`, mantendo o mesmo ID (`1`) e com os campos atualizados.
* **Status e resultado observados:** Status `200 OK`, retornou `"message": "Chamado editado"` com `id: 1`, `descricao` atualizada e `status: "resolvido"`.
* **Resultado:** Sucesso

---

## Passo 6 — Consultar os dois chamados novamente
* **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
* **Resultado esperado:** Primeiro chamado atualizado e segundo chamado preservado.
* **Status e resultado observados:**
  * `GET /chamados/1`: Status `200 OK`, retornou o chamado atualizado (`status: "resolvido"`).
  * `GET /chamados/2`: Status `200 OK`, retornou o chamado original intacto (`status: "aberto"`).
* **Resultado:** Sucesso

---

## Passo 7 — Excluir o primeiro chamado
* **Operação executada:** `DELETE /chamados/1`
* **Resultado esperado:** Status `204`, sem corpo na resposta.
* **Status e resultado observados (1ª execução):** Status `200 OK` com corpo `{"message": "Chamado removido com sucesso"}`. *(Falha detectada: a rota retornava 200 com JSON em vez de 204 sem corpo).*
* **Correção aplicada:** Atualizada a rota `DELETE /chamados/<int:chamado_id>` em `app.py` para retornar `"", 204` e atualizada a documentação Swagger.
* **Status e resultado observados (após correção):** Status `204 No Content`, sem corpo na resposta.
* **Resultado:** Sucesso (após correção)

---

## Passo 8 — Consultar o chamado excluído
* **Operação executada:** `GET /chamados/1`
* **Resultado esperado:** Status `404` e mensagem JSON informando que não foi encontrado.
* **Status e resultado observados:** Status `404 Not Found`, corpo:
  ```json
  {
    "message": "Chamado não encontrado"
  }
  ```
* **Resultado:** Sucesso

---

## Passo 9 — Listar novamente
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status `200` contendo apenas o segundo chamado (`id: 2`).
* **Status e resultado observados:** Status `200 OK`, retornou array contendo somente o chamado de `id: 2`.
* **Resultado:** Sucesso

---

## Passo 10 — Atualizar e excluir um ID inexistente
* **Operação executada:** `PUT /chamados/999` e `DELETE /chamados/999`
* **JSON enviado (`PUT /chamados/999`):**
  ```json
  {
    "titulo": "Teste inexistente",
    "descricao": "Tentativa de edição de ID que não existe.",
    "solicitante": "Usuário Teste",
    "prioridade": "baixa",
    "status": "aberto"
  }
  ```
* **Resultado esperado:** Status `404` em ambas as operações, sem alterar os registros existentes.
* **Status e resultado observados:**
  * `PUT /chamados/999`: Status `404 Not Found` com `{"message": "Chamado não encontrado"}`.
  * `DELETE /chamados/999`: Status `404 Not Found` com `{"message": "Chamado não encontrado"}`.
  * `GET /chamados`: Confirmou que o chamado de `id: 2` permaneceu inalterado.
* **Resultado:** Sucesso