from sqlalchemy.orm import Session

from app.clients import ollama_client
from app.schemas.pregunta import Fuente, Pregunta, Respuesta
from app.services.busqueda_service import buscar

INSTRUCCIONES = """Sos el asistente de seguridad de una planta siderúrgica.
Respondé solo con la información de los procedimientos que te paso.
Citá el código del procedimiento entre corchetes, por ejemplo [PS-001].
Si la respuesta no está en los procedimientos, decí: "No lo encuentro en los procedimientos, consultá con el área de seguridad."
Respondé en español, corto y en pasos si corresponde."""


def responder(sesion: Session, pregunta: Pregunta) -> Respuesta:
    fuentes = buscar(sesion, pregunta)
    mensajes = [
        {"role": "system", "content": INSTRUCCIONES},
        {"role": "user", "content": f"Procedimientos:\n{_armar_contexto(fuentes)}\n\nPregunta: {pregunta.texto}"},
    ]
    return Respuesta(respuesta=ollama_client.chatear(mensajes), fuentes=fuentes)


def _armar_contexto(fuentes: list[Fuente]) -> str:
    return "\n\n---\n\n".join(fuente.texto for fuente in fuentes)
