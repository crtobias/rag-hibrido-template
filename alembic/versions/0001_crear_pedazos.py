import sqlalchemy as sa
from alembic import op
from pgvector.sqlalchemy import Vector
from sqlalchemy.dialects.postgresql import TSVECTOR

revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("CREATE EXTENSION IF NOT EXISTS vector")
    op.create_table(
        "pedazos",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("documento", sa.String(100), nullable=False, index=True),
        sa.Column("titulo", sa.String(200), nullable=False),
        sa.Column("area", sa.String(100), nullable=False, index=True),
        sa.Column("texto", sa.Text, nullable=False),
        sa.Column("palabras", TSVECTOR, sa.Computed("to_tsvector('spanish', texto)", persisted=True)),
        sa.Column("embedding", Vector(768), nullable=False),
    )
    op.create_index("ix_pedazos_palabras", "pedazos", ["palabras"], postgresql_using="gin")
    op.create_index(
        "ix_pedazos_embedding",
        "pedazos",
        ["embedding"],
        postgresql_using="hnsw",
        postgresql_ops={"embedding": "vector_cosine_ops"},
    )


def downgrade() -> None:
    op.drop_table("pedazos")
