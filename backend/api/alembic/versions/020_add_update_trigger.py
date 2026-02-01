"""Add update trigger to bots table

Revision ID: 020_add_update_trigger
Revises: 010_create_all_tables
Create Date: 2026-01-27

"""
from alembic import op

revision = '020_add_update_trigger'
down_revision = '010_create_all_tables'
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.execute("""
        CREATE OR REPLACE FUNCTION update_timestamp()
        RETURNS TRIGGER AS $$
        BEGIN
            NEW.updated_at = NOW();
            RETURN NEW;
        END;
        $$ LANGUAGE plpgsql;
    """)
    
    op.execute("""
        CREATE TRIGGER update_bots_updated_at
        BEFORE UPDATE ON bots
        FOR EACH ROW
        EXECUTE FUNCTION update_timestamp();
    """)

def downgrade() -> None:
    op.execute("DROP TRIGGER IF EXISTS update_bots_updated_at ON bots;")
    op.execute("DROP FUNCTION IF EXISTS update_timestamp();")