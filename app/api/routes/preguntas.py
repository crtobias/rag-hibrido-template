from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import obtener_sesion
from app.core.seguridad import Usuario, exigir
from app.schemas.pregunta import Pregunta, Respuesta, ResultadoBusqueda
from app.services.busqueda_service import buscar
from app.services.respuesta_service import responder

router = APIRouter(tags=["preguntas"])
puede_buscar = exigir("buscar_procedimiento")


@router.post("/buscar", response_model=ResultadoBusqueda)
def buscar_pedazos(pregunta: Pregunta, usuario: Usuario = Depends(puede_buscar), sesion: Session = Depends(obtener_sesion)):
    return ResultadoBusqueda(fuentes=buscar(sesion, pregunta))


@router.post("/preguntar", response_model=Respuesta)
def preguntar(pregunta: Pregunta, usuario: Usuario = Depends(puede_buscar), sesion: Session = Depends(obtener_sesion)):
    return responder(sesion, pregunta)
