import os
from alembic import context
from alembic.script import ScriptDirectory
from alembic.runtime.migration import MigrationContext
from sqlalchemy import engine_from_config, pool
from logging.config import fileConfig
from app.models import Base
from app.utils.logger import get_logger
import sys

config = context.config
fileConfig(config.config_file_name)
target_metadata = Base.metadata

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL не задан в окружении!")

logger = get_logger("alembic")


def run_migrations():
    logger.info("Запуск миграций")
    connectable = engine_from_config(
        {},
        url=DATABASE_URL,
        poolclass=pool.NullPool,
    )
    try:
        with connectable.connect() as connection:
            context.configure(connection=connection, target_metadata=target_metadata)
            with context.begin_transaction():
                context.run_migrations()
    except Exception:
        logger.exception("Ошибка при выполнении миграций")
        sys.exit(1)
    logger.info("Миграции применены")
run_migrations()
