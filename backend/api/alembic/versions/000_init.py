from alembic import op

revision = "000_init"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.execute("CREATE EXTENSION IF NOT EXISTS pgcrypto;")
    op.execute("CREATE EXTENSION IF NOT EXISTS pg_stat_statements;")
    op.execute("GRANT pg_read_all_stats TO CURRENT_USER;")

def downgrade():
    op.execute("REVOKE pg_read_all_stats FROM CURRENT_USER;")
    op.execute("DROP EXTENSION IF EXISTS pg_stat_statements;")
    op.execute("DROP EXTENSION IF EXISTS pgcrypto;")
