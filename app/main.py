from fastapi import FastAPI

from app.api.routes import agente, documentos, preguntas, reportes

app = FastAPI(title="RAG híbrido")
app.include_router(documentos.router)
app.include_router(preguntas.router)
app.include_router(agente.router)
app.include_router(reportes.router)
