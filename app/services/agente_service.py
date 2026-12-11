from sqlalchemy.orm import Session

from app.agents import ejecutor, interprete
from app.core.seguridad import Usuario, puede
from app.schemas.agente import RespuestaAgente

FUERA_DE_ALCANCE = "Solo puedo ayudarte con procedimientos de seguridad y reportes de incidentes."
NO_ENTENDI = "No pude entender el pedido. Probá contarlo de otra forma."
SIN_PERMISO_REPORTE = "Tu rol no puede crear reportes. Avisale a tu supervisor."


def atender(texto: str, usuario: Usuario, sesion: Session) -> RespuestaAgente:
    solicitud = interprete.interpretar(texto)
    if solicitud is None:
        return RespuestaAgente(solicitud=None, respuesta=NO_ENTENDI, acciones=[])
    if solicitud.intencion == "fuera_de_alcance":
        return RespuestaAgente(solicitud=solicitud, respuesta=FUERA_DE_ALCANCE, acciones=[])
    if solicitud.intencion == "reportar_incidente" and not puede(usuario, "crear_reporte_incidente"):
        return RespuestaAgente(solicitud=solicitud, respuesta=SIN_PERMISO_REPORTE, acciones=[])
    respuesta, acciones = ejecutor.ejecutar(solicitud, usuario, sesion)
    return RespuestaAgente(solicitud=solicitud, respuesta=respuesta, acciones=acciones)
