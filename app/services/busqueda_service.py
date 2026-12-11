from sqlalchemy.orm import Session

from app.clients import ollama_client
from app.models import Pedazo
from app.repositories import pedazos_repository
from app.schemas.pregunta import Fuente, Pregunta

CONSTANTE_RRF = 60


def buscar(sesion: Session, pregunta: Pregunta) -> list[Fuente]:
    embedding = ollama_client.embedding_de_pregunta(pregunta.texto)
    candidatos = pregunta.cantidad * 3
    por_significado = pedazos_repository.buscar_por_significado(sesion, embedding, pregunta.area, candidatos)
    por_palabras = pedazos_repository.buscar_por_palabras(sesion, pregunta.texto, pregunta.area, candidatos)
    return _combinar([por_significado, por_palabras])[: pregunta.cantidad]


def _combinar(rankings: list[list[Pedazo]]) -> list[Fuente]:
    puntajes: dict[int, float] = {}
    pedazos: dict[int, Pedazo] = {}
    for ranking in rankings:
        for posicion, pedazo in enumerate(ranking):
            puntajes[pedazo.id] = puntajes.get(pedazo.id, 0) + 1 / (CONSTANTE_RRF + posicion + 1)
            pedazos[pedazo.id] = pedazo
    ordenados = sorted(puntajes, key=puntajes.get, reverse=True)
    return [_a_fuente(pedazos[id_], puntajes[id_]) for id_ in ordenados]


def _a_fuente(pedazo: Pedazo, puntaje: float) -> Fuente:
    return Fuente(documento=pedazo.documento, titulo=pedazo.titulo, area=pedazo.area, texto=pedazo.texto, puntaje=round(puntaje, 4))
