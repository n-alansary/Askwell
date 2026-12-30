"""Run the migrations as the admin user."""

from alembic import context
from sqlalchemy import create_engine

from askwell.config import admin_database_uri

# SQLAlchemy needs the driver's name in the URL.
url = admin_database_uri().replace("postgresql://", "postgresql+psycopg://", 1)

with create_engine(url).connect() as connection:
    context.configure(connection=connection)
    with context.begin_transaction():
        context.run_migrations()
