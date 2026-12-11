from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

VALORES_DE_RELLENO = {"ninguno", "ninguna", "n/a", "na", "-", "desconocido", "no sé", "no se", "nada", "x"}


class Incidente(BaseModel):
    lugar: str = Field(min_length=2, max_length=200)
    equipo: str = Field(min_length=2, max_length=200)
    descripcion: str = Field(min_length=15, max_length=1000)
    gravedad: Literal["baja", "media", "alta"]

    @field_validator("lugar", "equipo")
    @classmethod
    def sin_valores_de_relleno(cls, valor: str) -> str:
        if valor.strip().lower().rstrip(".") in VALORES_DE_RELLENO:
            raise ValueError("Tiene que ser un lugar o equipo real")
        return valor


class ReporteSalida(Incidente):
    model_config = ConfigDict(from_attributes=True)

    id: int
    estado: str
    creado_por: str
    aprobado_por: str | None
    creado_en: datetime
