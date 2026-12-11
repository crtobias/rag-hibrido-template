from typing import Literal

from pydantic import BaseModel, Field, model_validator

from app.schemas.reporte import Incidente


class MensajeUsuario(BaseModel):
    texto: str = Field(min_length=3, max_length=2000)


class SolicitudInterpretada(BaseModel):
    intencion: Literal["consultar_procedimiento", "reportar_incidente", "fuera_de_alcance"]
    consulta: str | None = Field(default=None, max_length=300)
    incidente: Incidente | None = None

    @model_validator(mode="after")
    def datos_segun_intencion(self):
        if self.intencion == "consultar_procedimiento" and not self.consulta:
            raise ValueError("Una consulta necesita el texto a buscar")
        if self.intencion == "reportar_incidente" and self.incidente is None:
            raise ValueError("Un reporte necesita los datos del incidente")
        return self


class RespuestaAgente(BaseModel):
    solicitud: SolicitudInterpretada | None
    respuesta: str
    acciones: list[str]
