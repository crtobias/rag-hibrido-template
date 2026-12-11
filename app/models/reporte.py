from datetime import datetime

from sqlalchemy import DateTime, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Reporte(Base):
    __tablename__ = "reportes"

    id: Mapped[int] = mapped_column(primary_key=True)
    lugar: Mapped[str] = mapped_column(String(200))
    equipo: Mapped[str] = mapped_column(String(200))
    descripcion: Mapped[str] = mapped_column(Text)
    gravedad: Mapped[str] = mapped_column(String(10))
    estado: Mapped[str] = mapped_column(String(30), default="pendiente_aprobacion")
    creado_por: Mapped[str] = mapped_column(String(100))
    aprobado_por: Mapped[str | None] = mapped_column(String(100), nullable=True)
    creado_en: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
