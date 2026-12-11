from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import obtener_sesion
from app.core.seguridad import Usuario, exigir
from app.schemas.pregunta import ResultadoCarga
from app.services.carga_service import cargar_documentos

router = APIRouter(prefix="/documentos", tags=["documentos"])


@router.post("/cargar", response_model=ResultadoCarga)
def cargar(usuario: Usuario = Depends(exigir("cargar_documentos")), sesion: Session = Depends(obtener_sesion)):
    return cargar_documentos(sesion)
