from app.core.database import SessionLocal
from app.services.carga_service import cargar_documentos

if __name__ == "__main__":
    with SessionLocal() as sesion:
        print(cargar_documentos(sesion))
