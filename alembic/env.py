from logging.config import fileConfig

import psycopg2
from alembic import context

from repos.config import PostgreConfig

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)


def run_migrations_offline() -> None:
    pg_config = PostgreConfig.from_env()
    context.configure(
        url=pg_config.dsn,
        target_metadata=None,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    pg_config = PostgreConfig.from_env()
    conn = psycopg2.connect(pg_config.dsn)
    try:
        context.configure(connection=conn, target_metadata=None)
        with context.begin_transaction():
            context.run_migrations()
    finally:
        conn.close()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
