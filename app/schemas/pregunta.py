from pydantic import BaseModel, Field


class Pregunta(BaseModel):
    texto: str = Field(min_length=3, max_length=500)
    area: str | None = None
    cantidad: int = Field(default=3, ge=1, le=10)


class Fuente(BaseModel):
    documento: str
    titulo: str
    area: str
    texto: str
    puntaje: float


class ResultadoBusqueda(BaseModel):
    fuentes: list[Fuente]


class Respuesta(BaseModel):
    respuesta: str
    fuentes: list[Fuente]


class ResultadoCarga(BaseModel):
    documentos: int
    pedazos: int
