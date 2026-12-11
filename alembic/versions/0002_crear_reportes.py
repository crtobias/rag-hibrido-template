import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "reportes",
        sa.Column("id", sa.Integer, primary_key=True),
        sa.Column("lugar", sa.String(200), nullable=False),
        sa.Column("equipo", sa.String(200), nullable=False),
        sa.Column("descripcion", sa.Text, nullable=False),
        sa.Column("gravedad", sa.String(10), nullable=False),
        sa.Column("estado", sa.String(30), nullable=False, server_default="pendiente_aprobacion"),
        sa.Column("creado_por", sa.String(100), nullable=False),
        sa.Column("aprobado_por", sa.String(100), nullable=True),
        sa.Column("creado_en", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("reportes")
