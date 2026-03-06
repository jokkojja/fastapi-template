# fastapi-template

Production-ready FastAPI project template with PostgreSQL, Alembic migrations, Docker, and a clean three-layer architecture.

## Stack

- **FastAPI** + **uvicorn**
- **psycopg2** (raw SQL, connection pooling)
- **Alembic** (migrations)
- **Docker** + **nginx**
- **Poetry**

## Project Structure

```
├── api/                  # HTTP layer
│   ├── config.py         # ApiConfig (PORT, LOG_LEVEL)
│   └── rest/
│       ├── app.py        # FastAPI app, lifespan, middleware
│       └── dependencies.py
├── services/             # Business logic
├── repos/                # Data access
│   ├── repo.py           # Abstract base
│   ├── postgre.py        # Postgre (psycopg2 connection pool)
│   ├── config.py         # PostgreConfig
│   ├── controllers.py    # DatabaseResponse[T]
│   └── models/           # DB row dataclasses
├── alembic/              # Migrations
├── init_db/              # Postgres init SQL (runs on first container start)
├── scripts/
│   └── run_migrations.sh
├── environment.py        # EnvVar helper
├── logs.py               # LogLevel enum
├── app_globals.py        # Shared app state (lifespan)
└── __main__.py           # Entry point
```

## Getting Started

**1. Install dependencies**
```bash
poetry install
```

**2. Configure environment**

Create a `.env` file:
```env
PORT=8000
LOG_LEVEL=info

PG_HOST=localhost
PG_PORT=5432
PG_USER=user
PG_PASSWORD=password
PG_DATABASE=database
```

**3. Start infrastructure**
```bash
make up
```

**4. Run migrations**
```bash
make migrate
```

**5. Run the app**
```bash
make run
```

## Makefile

| Target | Description |
|---|---|
| `make up` | Start all Docker services in the background |
| `make down` | Stop all Docker services |
| `make migrate` | Apply all pending Alembic migrations |
| `make run` | Start the FastAPI app |

## Docker Compose Services

| Service | Image | Ports | Notes |
|---|---|---|---|
| `postgres` | postgres:15 | `5432` | Runs `init_db/001-create-database.sql` on first start |
| `nginx` | nginx:alpine | `80`, `3000` | `3000` is reserved for a UI; config mounted from `nginx/nginx.conf` |

On first postgres start, `init_db/001-create-database.sql` creates the `user` / `database` with full privileges.

## Architecture

The codebase follows a strict three-layer separation:

```
api  →  services  →  repos
```

- **`api/`** handles HTTP concerns only: routing, request/response schemas, middleware, dependency injection.
- **`services/`** contains business logic. Services are injected with repo instances.
- **`repos/`** handles data access only. `Postgre` wraps a `ThreadedConnectionPool` and exposes a `_conn()` context manager. Repo methods return `DatabaseResponse[T]`.

**Config**: every config object is a frozen dataclass with a `from_env()` classmethod. Never read `os.getenv` directly — use `EnvVar.get_required()` or `EnvVar.get_or_default()` from `environment.py`.

**Shared state**: initialize heavy resources (DB connections, clients) in `AppGlobals.create()`. They are stored in `app.state.globals` via the FastAPI lifespan and accessed in handlers via `Depends(get_app_globals)`.

## Adding a New Endpoint

1. Create a router in `api/rest/routers/`
2. Register it in `__main__.py:run_api()`
3. Add Pydantic schemas in `api/schemas/`
4. Add business logic to a service in `services/`
5. Add DB queries to a repo method in `repos/`

## Migrations

```bash
# Create a new migration
alembic revision -m "create users table"

# Apply migrations
alembic upgrade head

# Rollback one step
alembic downgrade -1
```

Alembic connects via psycopg2 using the same env vars as the app (`PG_*`). No SQLAlchemy models are required.

## Docker

The `Dockerfile` builds the app image. Migrations run automatically before the server starts via `scripts/run_migrations.sh`.

```bash
docker build -t fastapi-template .
docker run --env-file .env fastapi-template
```
