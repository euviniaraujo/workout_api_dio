# Workout API

Projeto de API desenvolvido para gerenciamento de atletas, com cadastro, consulta e paginação de informações. Este projeto foi criado como desafio prático da **Digital Innovation One (DIO)** para reforçar conceitos de FastAPI, SQLAlchemy, PostgreSQL e boas práticas de desenvolvimento de APIs.

## Funcionalidades

- Cadastro de atletas com informações:
  - Nome
  - CPF
  - Centro de Treinamento
  - Categoria
- Consulta de atletas com **query parameters**:
  - `nome`
  - `cpf`
- Retorno customizado de endpoints GET:
  - `GET /atletas` retorna `nome`, `centro_treinamento` e `categoria`
- Manipulação de exceções de integridade de dados:
  - Mensagem: “Já existe um atleta cadastrado com o cpf: x”
  - Status code: `303`
- Paginação utilizando `fastapi-pagination`:
  - Parâmetros: `limit` e `offset`

## Tecnologias Utilizadas

- Python 3.13
- FastAPI
- SQLAlchemy (ORM)
- asyncpg (PostgreSQL Async)
- PostgreSQL
- fastapi-pagination
