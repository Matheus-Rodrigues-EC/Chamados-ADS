# Registro de testes manuais — Chamados-ADS

**Aluno:** Antonio Matheus Rodrigues e Silva  
**Cliente HTTP:** a preencher (Swagger UI, Postman ou outro)  
**Data e versão testada:** a preencher  
**Situação:** roteiro preparado; resultados HTTP ainda não observados nesta revisão.

## Preparação

Use um clone separado com banco novo, sem excluir o banco de trabalho. Execute `uv sync --locked`, `uv run flask --app app init-db` e `uv run flask --app app run`. Acesse `http://127.0.0.1:5000/apidocs/`. Envie JSON com `Content-Type: application/json`. Nos testes abaixo, substitua `1` pelo ID obtido no primeiro cadastro, e confirme que `999999` não existe. Caso exista, escolha outro ID inexistente.

Registre o código HTTP e o corpo efetivamente recebido em cada campo **Observado**. Não marque como aprovado antes da execução. As respostas descritas como esperadas são critérios, não evidências de execução.

## Formato esperado de erro

```json
{
  "message": "Dados inválidos.",
  "errors": {
    "titulo": "Campo obrigatório."
  }
}
```

## 1. Cadastro válido

**Requisição:** `POST /chamados`

```json
{
  "titulo": "Erro no sistema",
  "descricao": "Falha no login",
  "solicitante": "Ana Souza",
  "prioridade": "alta"
}
```

**Esperado:** 201; `message: Chamado criado`; objeto `chamado` com ID inteiro gerado, campos enviados e `status: aberto`. Anote o ID.

**Verificação adicional:** GET /chamados/1 deve retornar o registro criado.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 2. Campo obrigatório ausente

**Requisição:** `POST /chamados`

```json
{
  "descricao": "Falha no login",
  "solicitante": "Ana Souza",
  "prioridade": "alta"
}
```

**Esperado:** 400; `errors.titulo`: Campo obrigatório.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 3. Campo nulo

**Requisição:** `POST /chamados`

```json
{
  "titulo": "Erro no sistema",
  "descricao": "Falha no login",
  "solicitante": null,
  "prioridade": "alta"
}
```

**Esperado:** 400; `errors.solicitante`: O valor não pode ser nulo.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 4. Tipo incorreto

**Requisição:** `POST /chamados`

```json
{
  "titulo": "Erro no sistema",
  "descricao": 123,
  "solicitante": "Ana Souza",
  "prioridade": "alta"
}
```

**Esperado:** 400; `errors.descricao`: O campo deve ser do tipo string.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 5. Texto vazio

**Requisição:** `POST /chamados`

```json
{
  "titulo": "",
  "descricao": "Falha no login",
  "solicitante": "Ana Souza",
  "prioridade": "alta"
}
```

**Esperado:** 400; `errors.titulo`: O campo não pode ser vazio.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 6. Somente espaços

**Requisição:** `POST /chamados`

```json
{
  "titulo": "   ",
  "descricao": "Falha no login",
  "solicitante": "Ana Souza",
  "prioridade": "alta"
}
```

**Esperado:** 400; `errors.titulo`: O campo não pode ser vazio.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 7. Campo extra ID

**Requisição:** `POST /chamados`

```json
{
  "titulo": "Erro no sistema",
  "descricao": "Falha no login",
  "solicitante": "Ana Souza",
  "prioridade": "alta",
  "id": 10
}
```

**Esperado:** 400; `errors.id`: Campo não permitido nesta operação.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 8. Status enviado no cadastro

**Requisição:** `POST /chamados`

```json
{
  "titulo": "Erro no sistema",
  "descricao": "Falha no login",
  "solicitante": "Ana Souza",
  "prioridade": "alta",
  "status": "aberto"
}
```

**Esperado:** 400; `errors.status`: Campo não permitido nesta operação.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 9. Prioridade inválida

**Requisição:** `POST /chamados`

```json
{
  "titulo": "Erro no sistema",
  "descricao": "Falha no login",
  "solicitante": "Ana Souza",
  "prioridade": "urgente"
}
```

**Esperado:** 400; `errors.prioridade`: Use um dos seguintes valores: baixa, media, alta.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 10. Prioridade com grafia incorreta

**Requisição:** `POST /chamados`

```json
{
  "titulo": "Erro no sistema",
  "descricao": "Falha no login",
  "solicitante": "Ana Souza",
  "prioridade": "Alta"
}
```

**Esperado:** 400; erro em `prioridade`.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 11. Status inválido na atualização

**Requisição:** `PUT /chamados/1`

```json
{
  "titulo": "Erro no sistema",
  "descricao": "Problema solucionado",
  "solicitante": "Ana Souza",
  "prioridade": "baixa",
  "status": "resolvido"
}
```

**Esperado:** 400; `errors.status`: Use um dos seguintes valores: aberto, em_andamento, fechado.

**Verificação adicional:** GET /chamados/1 deve manter todos os valores anteriores.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 12. Múltiplos erros

**Requisição:** `POST /chamados`

```json
{
  "descricao": "   ",
  "solicitante": null,
  "prioridade": "urgente",
  "id": 10,
  "status": "aberto"
}
```

**Esperado:** 400; `errors` deve identificar `titulo`, `descricao`, `solicitante`, `prioridade`, `id` e `status`.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 13. Status obrigatório no PUT

**Requisição:** `PUT /chamados/1`

```json
{
  "titulo": "Erro no sistema",
  "descricao": "Problema solucionado",
  "solicitante": "Ana Souza",
  "prioridade": "baixa"
}
```

**Esperado:** 400; `errors.status`: Campo obrigatório.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 14. ID proibido no PUT

**Requisição:** `PUT /chamados/1`

```json
{
  "titulo": "Erro no sistema",
  "descricao": "Problema solucionado",
  "solicitante": "Ana Souza",
  "prioridade": "baixa",
  "status": "fechado",
  "id": 1
}
```

**Esperado:** 400; erro em `id`.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 15. Atualização válida

**Requisição:** `PUT /chamados/1`

```json
{
  "titulo": "Erro no sistema",
  "descricao": "Problema solucionado",
  "solicitante": "Ana Souza",
  "prioridade": "baixa",
  "status": "fechado"
}
```

**Esperado:** 200; `message: Chamado editado`; objeto `chamado` com mesmo ID, descrição alterada, prioridade `baixa` e status `fechado`.

**Verificação adicional:** GET /chamados/1 deve confirmar os dados persistidos.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 16. GET de ID inexistente

**Requisição:** `GET /chamados/999999`

**Esperado:** 404; corpo `{"message": "Chamado não encontrado"}`.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 17. PUT de ID inexistente

**Requisição:** `PUT /chamados/999999`

```json
{
  "titulo": "Erro no sistema",
  "descricao": "Problema solucionado",
  "solicitante": "Ana Souza",
  "prioridade": "baixa",
  "status": "fechado"
}
```

**Esperado:** 404; corpo `{"message": "Chamado não encontrado"}`.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 18. DELETE de ID inexistente

**Requisição:** `DELETE /chamados/999999`

**Esperado:** 404; corpo `{"message": "Chamado não encontrado"}`.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 19. POST recusado sem alteração no banco

**Requisição:** `POST /chamados`

```json
{
  "titulo": "Erro no sistema",
  "descricao": "Falha no login",
  "solicitante": "Ana Souza",
  "prioridade": "urgente"
}
```

**Esperado:** 400; erro em `prioridade`.

**Verificação adicional:** Execute GET /chamados antes e depois do POST; compare a lista completa por ID. Deve ser idêntica.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 20. PUT recusado sem alteração no banco

**Requisição:** `PUT /chamados/1`

```json
{
  "titulo": "Título que não deve ser salvo",
  "descricao": "Problema solucionado",
  "solicitante": "Ana Souza",
  "prioridade": "baixa",
  "status": "resolvido"
}
```

**Esperado:** 400; erro em `status`.

**Verificação adicional:** Execute GET /chamados/1 antes e depois do PUT; todos os campos devem permanecer iguais. Compare também GET /chamados.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 21. Corpo JSON não objeto

**Requisição:** `POST /chamados`

```json
[]
```

**Esperado:** 400; `errors.corpo`: O corpo da requisição deve ser um objeto JSON.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## 22. Exclusão válida

**Requisição:** `DELETE /chamados/1`

**Esperado:** 204; corpo vazio.

**Verificação adicional:** GET /chamados/1 deve retornar 404.

**Observado:** Pendente — registrar código HTTP, corpo e resultado da verificação, quando aplicável.

**Resultado:** Não executado.

## Verificação adicional da documentação e persistência

- Abra `/apispec_1.json` e confira `required`, `minLength`, `additionalProperties: false`, `enum` e respostas 400/404. Confirme que o schema Cadastro não contém status nem id.
- Em um banco de teste, cadastre um chamado, encerre o servidor, execute novamente `init-db` e reinicie a API. Consulte o ID e confirme que o registro permanece intacto.

**Observado:** Pendente.

## Conclusão

Preencher após a execução com os casos aprovados, reprovados e eventuais correções. Os testes anteriores à adoção do SQLite não comprovam o comportamento desta versão.
