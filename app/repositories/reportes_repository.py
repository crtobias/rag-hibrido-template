from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Reporte


def guardar(sesion: Session, reporte: Reporte) -> Reporte:
    sesion.add(reporte)
    sesion.commit()
    sesion.refresh(reporte)
    return reporte


def buscar_por_id(sesion: Session, reporte_id: int) -> Reporte | None:
    return sesion.get(Reporte, reporte_id)


def listar(sesion: Session) -> list[Reporte]:
    return list(sesion.scalars(select(Reporte).order_by(Reporte.id.desc())))
