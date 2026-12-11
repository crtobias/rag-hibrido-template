from pgvector.sqlalchemy import Vector
from sqlalchemy import Computed, String, Text
from sqlalchemy.dialects.postgresql import TSVECTOR
from sqlalchemy.orm import Mapped, mapped_column

from app.core.config import settings
from app.core.database import Base


class Pedazo(Base):
    __tablename__ = "pedazos"

    id: Mapped[int] = mapped_column(primary_key=True)
    documento: Mapped[str] = mapped_column(String(100), index=True)
    titulo: Mapped[str] = mapped_column(String(200))
    area: Mapped[str] = mapped_column(String(100), index=True)
    texto: Mapped[str] = mapped_column(Text)
    palabras: Mapped[str] = mapped_column(TSVECTOR, Computed("to_tsvector('spanish', texto)", persisted=True))
    embedding: Mapped[list[float]] = mapped_column(Vector(settings.dimensiones_embedding))
