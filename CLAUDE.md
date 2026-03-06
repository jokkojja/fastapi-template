# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Install dependencies
poetry install

# Start infrastructure (postgres + nginx)
make up

# Stop infrastructure
make down

# Run migrations
make migrate

# Run the app (via Poetry script entry point)
make run          # → poetry run start

# Create a new migration
alembic revision -m "description"

# Rollback one step
alembic downgrade -1
```

## Architecture

The codebase follows a strict three-layer architecture: `api → services → repos`.

- **`api/`** — HTTP layer. `rest/app.py` creates the FastAPI app with lifespan and middleware. Routers are registered in `__main__.py:run_api()`. `rest/dependencies.py` exposes FastAPI `Depends`-compatible accessors for `AppGlobals`.
- **`services/`** — Business logic. Services receive repo instances via constructor injection and implement use cases.
- **`repos/`** — Data access only. `Postgre` manages a `ThreadedConnectionPool` and exposes a `_conn()` context manager yielding a psycopg2 cursor. `Repo` is the abstract base. `controllers.py` defines `DatabaseResponse[T]` — the standard return type for repo methods.

**Config pattern**: every config object is a frozen dataclass with a `from_env()` classmethod. `environment.py:EnvVar` is the single point for reading env vars with type coercion.

**App startup**: `AppGlobals.create()` is called in the lifespan and stored in `app.state.globals`. Access it in request handlers via `Depends(get_app_globals)` from `api/rest/dependencies.py`.

**Migrations**: Alembic uses psycopg2 directly (no SQLAlchemy engine). `alembic/env.py` reads DB coordinates from env vars via `PostgreConfig.from_env()`. Migration files go in `alembic/versions/` as standard `{rev}_{slug}.py` files.

**Infrastructure**: `docker-compose.yaml` runs postgres (port 5432) and nginx (ports 80, 3000). The postgres container runs `init_db/001-create-database.sql` on first start, creating user `user` / password `password` / database `database`.

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `PORT` | yes | uvicorn listen port |
| `LOG_LEVEL` | no | `info` (default) or `debug` |
| `PG_HOST` | yes | postgres host |
| `PG_PORT` | yes | postgres port |
| `PG_USER` | yes | postgres user |
| `PG_PASSWORD` | yes | postgres password |
| `PG_DATABASE` | yes | postgres database name |
