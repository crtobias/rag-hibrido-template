from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import obtener_sesion
from app.core.seguridad import Usuario, exigir
from app.schemas.reporte import ReporteSalida
from app.services import reportes_service

router = APIRouter(prefix="/reportes", tags=["reportes"])


@router.get("", response_model=list[ReporteSalida])
def listar(usuario: Usuario = Depends(exigir("aprobar_reporte")), sesion: Session = Depends(obtener_sesion)):
    return reportes_service.listar_reportes(sesion)


@router.post("/{reporte_id}/aprobar", response_model=ReporteSalida)
def aprobar(reporte_id: int, usuario: Usuario = Depends(exigir("aprobar_reporte")), sesion: Session = Depends(obtener_sesion)):
    return reportes_service.aprobar_reporte(sesion, reporte_id, usuario)
