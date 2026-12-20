# Projeto Final Back-end EBAC

API inspirada na PokéAPI, desenvolvida com FastAPI. O projeto consulta dados públicos da PokéAPI, mantém cache em Redis e permite cadastrar Pokémon próprios em um banco relacional usando SQLAlchemy.

## Tecnologias

- Python
- FastAPI e Pydantic
- SQLAlchemy
- PostgreSQL
- Redis
- Docker Compose
- Pytest

## Estrutura

```text
app/       inicialização da aplicação FastAPI
database/  conexão com o banco e modelos
routes/    rotas da PokéAPI e dos Pokémon cadastrados
Tests/     testes automatizados
Frontend/  interface simples incluída no repositório
```

## Configuração do ambiente

O projeto usa arquivos de ambiente diferentes conforme a forma de execução:

- `.env`: configuração local para rodar os testes com SQLite.
- `.env.docker`: configuração usada pelo Docker Compose para conectar a aplicação ao PostgreSQL e ao Redis.

Crie seu arquivo de configuração local a partir do exemplo:

```bash
cp .env.example .env
cp .env.docker.example .env.docker
```

Com Docker Compose:

```bash
docker compose up --build
```

Depois que os serviços estiverem ativos, a API estará disponível em `http://localhost:8000`. A interface interativa do Swagger fica em `http://localhost:8000/docs` e o esquema OpenAPI em `http://localhost:8000/openapi.json`.

Para executar a suíte de testes:

```bash
pytest
```

## Endpoints

### Pokémon da PokéAPI

Essas rotas consultam a PokéAPI pública e usam Redis para armazenar respostas em cache.

| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/pokeapi/all` | Lista Pokémon com paginação. Aceita `limit` (padrão `10`) e `offset` (padrão `10`) como parâmetros de consulta. |
| `GET` | `/pokeapi/{id}` | Busca um Pokémon pelo ID na PokéAPI. |

Exemplo:

```http
GET /pokeapi/all?limit=10&offset=0
```

```http
GET /pokeapi/25
```

### Pokémon cadastrados na aplicação

Essas rotas gravam e consultam registros no banco relacional.

| Método | Rota | Descrição |
|---|---|---|
| `POST` | `/criar-pokemon` | Cadastra um Pokémon. Retorna `409 Conflict` se já existir outro com o mesmo nome. |
| `GET` | `/pokemons` | Lista os Pokémon cadastrados. |
| `GET` | `/pokemon/{name}` | Busca um Pokémon cadastrado pelo nome. |
| `PUT` | `/atualizar-pokemon/{old_name}` | Atualiza o registro identificado pelo nome atual. |
| `DELETE` | `/deletar-pokemon/{name}` | Exclui o registro identificado pelo nome. |

Exemplo de corpo para criação e atualização:

```json
{
  "name": "pikachu",
  "height": 4,
  "weight": 60,
  "types": ["electric"],
  "level": 5
}
```

`level` pode ser omitido; o modelo aplica o valor padrão `1`. O nome não pode ser vazio, `height` e `weight` devem ser positivos, `types` deve conter pelo menos um tipo e `level` deve estar entre 1 e 100.

Exemplo de atualização:

```http
PUT /atualizar-pokemon/pikachu
```

O corpo da requisição contém os novos dados do Pokémon. Se o nome informado já pertencer a outro registro, a rota retorna `409 Conflict`. Registros inexistentes retornam `404 Not Found` nas rotas de busca, atualização e exclusão.

## Variáveis de ambiente

Configure as variáveis localmente em `.env` com base em `.env.example`:

| Variável | Uso |
|---|---|
| `POSTGRES_USER` | Usuário criado no container do PostgreSQL. |
| `POSTGRES_PASSWORD` | Senha do usuário do PostgreSQL. Use uma senha local segura e não a publique. |
| `POSTGRES_DB` | Nome do banco criado no PostgreSQL. |
| `DATABASE_URL` | URL usada pelo SQLAlchemy para conectar a aplicação ao PostgreSQL. |
| `REDIS_URL` | URL de conexão com o Redis usado pelo cache. |

## Histórico de desenvolvimento

Desconsiderei ajustes pequenos e correções pontuais que fiz desnecessariamente na epoca.

| Data | Marco | Commit |
|---|---|---|
| 4 jun. 2026 | Inclusão do Dockerfile | [`dockerfile`](https://github.com/Bno9/Projeto-final-back-end-ebac/commit/24637c6) |
| 11 jun. 2026 | Exemplos para a documentação do Swagger | [`docs/exemplos no swagger`](https://github.com/Bno9/Projeto-final-back-end-ebac/commit/7749dc3) |
| 13 jun. 2026 | Cache Redis para as consultas da PokéAPI | [`feature/cache com redis nas rotas da pokeapi`](https://github.com/Bno9/Projeto-final-back-end-ebac/commit/d27e99b) |
| 13 jun. 2026 | Testes para o cache Redis | [`test/redis testes`](https://github.com/Bno9/Projeto-final-back-end-ebac/commit/ce295d7) |
| 14 jun. 2026 | Paginação com `limit` e `offset` | [`feature/limit_offset`](https://github.com/Bno9/Projeto-final-back-end-ebac/commit/8f87509) |
| 17 jun. 2026 | Refatoração e tratamento de erros | [`refatoração do código e tratativa de erros`](https://github.com/Bno9/Projeto-final-back-end-ebac/commit/0821fbc) |
| 18 jun. 2026 | Verificação de nomes duplicados na atualização | [`verificação de duplicidade de nome na atualização`](https://github.com/Bno9/Projeto-final-back-end-ebac/commit/1a859f5) |

[Consulte o histórico completo de commits da branch `main`](https://github.com/Bno9/Projeto-final-back-end-ebac/commits/main).

## Aplicação publicada

[abrir a API](https://projeto-final-back-end-ebac.onrender.com/)
