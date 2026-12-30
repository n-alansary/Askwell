"""create agent user

Revision ID: 613502a8c894
Revises:
Create Date: 2026-12-30 15:33:57

"""

import os

from alembic import op
from psycopg import sql

revision = "613502a8c894"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # sql.Literal quotes the password safely, whatever characters it has.
    create_role = sql.SQL("CREATE ROLE askwell_reader LOGIN PASSWORD {}").format(
        sql.Literal(os.environ["AGENT_DB_PASSWORD"])
    )
    op.get_bind().connection.driver_connection.execute(create_role)
    op.execute("ALTER ROLE askwell_reader SET default_transaction_read_only = on")
    op.execute("ALTER ROLE askwell_reader SET statement_timeout = '10s'")


def downgrade() -> None:
    op.execute("DROP ROLE askwell_reader")
