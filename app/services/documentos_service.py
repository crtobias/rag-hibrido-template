from dataclasses import dataclass
from pathlib import Path

from app.core.config import settings


@dataclass
class Documento:
    nombre: str
    titulo: str
    area: str
    pedazos: list[str]


def leer_documentos(carpeta: Path) -> list[Documento]:
    return [_leer_documento(ruta) for ruta in sorted(carpeta.glob("*.md"))]


def _leer_documento(ruta: Path) -> Documento:
    lineas = ruta.read_text().splitlines()
    titulo = lineas[0].removeprefix("# ")
    area = lineas[1].split("·")[0].removeprefix("Área:").strip()
    cuerpo = [linea for linea in lineas[2:] if linea.strip()]
    return Documento(ruta.stem, titulo, area, _cortar_en_pedazos(titulo, cuerpo))


def _cortar_en_pedazos(titulo: str, lineas: list[str]) -> list[str]:
    pedazos, actual = [], []
    for linea in lineas:
        if actual and len(" ".join(actual + [linea])) > settings.largo_maximo_pedazo:
            pedazos.append(actual)
            actual = actual[-1:]
        actual.append(linea)
    if actual:
        pedazos.append(actual)
    return [f"{titulo}\n" + "\n".join(pedazo) for pedazo in pedazos]
