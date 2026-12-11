from dataclasses import dataclass
from enum import Enum

from fastapi import Depends, Header, HTTPException


class Rol(str, Enum):
    lector = "lector"
    operador = "operador"
    supervisor = "supervisor"


PERMISOS: dict[Rol, set[str]] = {
    Rol.lector: {"buscar_procedimiento"},
    Rol.operador: {"buscar_procedimiento", "crear_reporte_incidente"},
    Rol.supervisor: {"buscar_procedimiento", "crear_reporte_incidente", "aprobar_reporte", "cargar_documentos"},
}


@dataclass(frozen=True)
class Usuario:
    nombre: str
    rol: Rol


USUARIOS_DE_PRUEBA = {
    "token-operario": Usuario("Juan", Rol.lector),
    "token-tecnico": Usuario("Ana", Rol.operador),
    "token-supervisor": Usuario("Laura", Rol.supervisor),
}


def puede(usuario: Usuario, permiso: str) -> bool:
    return permiso in PERMISOS[usuario.rol]


def usuario_actual(authorization: str = Header(default="")) -> Usuario:
    usuario = USUARIOS_DE_PRUEBA.get(authorization.removeprefix("Bearer "))
    if usuario is None:
        raise HTTPException(status_code=401, detail="Token inválido")
    return usuario


def exigir(permiso: str):
    def verificar(usuario: Usuario = Depends(usuario_actual)) -> Usuario:
        if not puede(usuario, permiso):
            raise HTTPException(status_code=403, detail=f"Tu rol no permite {permiso}")
        return usuario

    return verificar
