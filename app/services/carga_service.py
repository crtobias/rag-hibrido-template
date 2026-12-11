from sqlalchemy.orm import Session

from app.clients import ollama_client
from app.core.config import settings
from app.models import Pedazo
from app.repositories import pedazos_repository
from app.schemas.pregunta import ResultadoCarga
from app.services.documentos_service import leer_documentos


def cargar_documentos(sesion: Session) -> ResultadoCarga:
    documentos = leer_documentos(settings.carpeta_docs)
    pedazos_repository.borrar_todos(sesion)
    total = 0
    for documento in documentos:
        embeddings = ollama_client.embeddings_de_documentos(documento.pedazos)
        pedazos = [
            Pedazo(documento=documento.nombre, titulo=documento.titulo, area=documento.area, texto=texto, embedding=embedding)
            for texto, embedding in zip(documento.pedazos, embeddings)
        ]
        pedazos_repository.guardar(sesion, pedazos)
        total += len(pedazos)
    sesion.commit()
    return ResultadoCarga(documentos=len(documentos), pedazos=total)
