from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.seguridad import Usuario
from app.models import Reporte
from app.repositories import reportes_repository
from app.schemas.reporte import Incidente


def crear_reporte(sesion: Session, incidente: Incidente, usuario: Usuario) -> Reporte:
    reporte = Reporte(**incidente.model_dump(), creado_por=usuario.nombre, estado="pendiente_aprobacion")
    return reportes_repository.guardar(sesion, reporte)


def aprobar_reporte(sesion: Session, reporte_id: int, usuario: Usuario) -> Reporte:
    reporte = reportes_repository.buscar_por_id(sesion, reporte_id)
    if reporte is None:
        raise HTTPException(status_code=404, detail="Reporte no encontrado")
    if reporte.creado_por == usuario.nombre:
        raise HTTPException(status_code=409, detail="No podés aprobar un reporte propio")
    reporte.estado = "aprobado"
    reporte.aprobado_por = usuario.nombre
    return reportes_repository.guardar(sesion, reporte)


def listar_reportes(sesion: Session) -> list[Reporte]:
    return reportes_repository.listar(sesion)
