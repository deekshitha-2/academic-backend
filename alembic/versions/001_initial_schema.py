"""Initial schema migration"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


def upgrade():
    """Create all tables"""
    # This is a placeholder for actual migration
    # In practice, you would use alembic revision --autogenerate
    pass


def downgrade():
    """Drop all tables"""
    pass
