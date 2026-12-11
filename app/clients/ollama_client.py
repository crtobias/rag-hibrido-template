import httpx

from app.core.config import settings


def embeddings_de_documentos(textos: list[str]) -> list[list[float]]:
    return _embeddings([f"search_document: {texto}" for texto in textos])


def embedding_de_pregunta(pregunta: str) -> list[float]:
    return _embeddings([f"search_query: {pregunta}"])[0]


def chatear(mensajes: list[dict]) -> str:
    return _chat({"messages": mensajes})["content"]


def chatear_json(mensajes: list[dict], esquema: dict) -> str:
    return _chat({"messages": mensajes, "format": esquema})["content"]


def chatear_con_tools(mensajes: list[dict], tools: list[dict]) -> dict:
    return _chat({"messages": mensajes, "tools": tools})


def _chat(cuerpo: dict) -> dict:
    respuesta = httpx.post(
        f"{settings.ollama_url}/api/chat",
        json={"model": settings.modelo_chat, "stream": False, "options": {"temperature": 0}, **cuerpo},
        timeout=300,
    )
    respuesta.raise_for_status()
    return respuesta.json()["message"]


def _embeddings(textos: list[str]) -> list[list[float]]:
    respuesta = httpx.post(
        f"{settings.ollama_url}/api/embed",
        json={"model": settings.modelo_embeddings, "input": textos},
        timeout=120,
    )
    respuesta.raise_for_status()
    return respuesta.json()["embeddings"]
