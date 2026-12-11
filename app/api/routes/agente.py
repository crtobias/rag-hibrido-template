from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import obtener_sesion
from app.core.seguridad import Usuario, usuario_actual
from app.schemas.agente import MensajeUsuario, RespuestaAgente
from app.services.agente_service import atender

router = APIRouter(tags=["agente"])


@router.post("/agente", response_model=RespuestaAgente)
def hablar_con_agente(
    mensaje: MensajeUsuario,
    usuario: Usuario = Depends(usuario_actual),
    sesion: Session = Depends(obtener_sesion),
):
    return atender(mensaje.texto, usuario, sesion)
