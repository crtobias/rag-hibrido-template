import re

from sqlalchemy import delete, func, select
from sqlalchemy.orm import Session

from app.models import Pedazo


def borrar_todos(sesion: Session) -> None:
    sesion.execute(delete(Pedazo))


def guardar(sesion: Session, pedazos: list[Pedazo]) -> None:
    sesion.add_all(pedazos)


def buscar_por_significado(sesion: Session, embedding: list[float], area: str | None, cantidad: int) -> list[Pedazo]:
    consulta = select(Pedazo).order_by(Pedazo.embedding.cosine_distance(embedding)).limit(cantidad)
    return list(sesion.scalars(_filtrar_por_area(consulta, area)))


def buscar_por_palabras(sesion: Session, texto: str, area: str | None, cantidad: int) -> list[Pedazo]:
    palabras = [palabra for palabra in re.findall(r"\w+", texto.lower()) if len(palabra) > 2]
    if not palabras:
        return []
    tsquery = func.to_tsquery("spanish", " | ".join(palabras))
    consulta = (
        select(Pedazo)
        .where(Pedazo.palabras.op("@@")(tsquery))
        .order_by(func.ts_rank(Pedazo.palabras, tsquery).desc())
        .limit(cantidad)
    )
    return list(sesion.scalars(_filtrar_por_area(consulta, area)))


def _filtrar_por_area(consulta, area: str | None):
    return consulta.where(Pedazo.area == area) if area else consulta
