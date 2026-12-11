# RAG híbrido — template

Template de **RAG híbrido 100% local**: búsqueda por significado (embeddings) + búsqueda por palabras (full-text), combinadas con **Reciprocal Rank Fusion**, respuestas con citas y un **agente con tools** protegido por roles. Corre todo en tu máquina con Ollama: sin APIs pagas, sin mandar datos afuera.

Viene con un set de documentos de ejemplo (procedimientos de seguridad industrial ficticios) para probarlo de una. Cambiás `docs/` por los tuyos y listo.

## Tecnologías

- **Python 3.12** + **FastAPI** (API) + **Pydantic** (validación)
- **PostgreSQL 17** + **pgvector** (vectores, índice HNSW) + **full-text search** de Postgres (`tsvector` en español, índice GIN)
- **SQLAlchemy 2** + **Alembic** (modelos y migraciones)
- **Ollama**: `nomic-embed-text` para embeddings y `qwen2.5:7b` para chat y tools
- **uv** (dependencias) y **Docker Compose** (base de datos)

## Qué hace

| Endpoint | Qué hace |
|---|---|
| `POST /documentos/cargar` | Lee `docs/*.md`, los corta en pedazos, genera embeddings y los guarda |
| `POST /buscar` | Búsqueda híbrida: vectores + palabras, fusionadas con RRF |
| `POST /preguntar` | RAG clásico: busca y responde solo con lo encontrado, citando `[PS-001]` |
| `POST /agente` | Agente en dos pasos: un intérprete pasa el mensaje a JSON validado y un ejecutor usa tools según la intención y el rol |
| `GET /reportes` · `POST /reportes/{id}/aprobar` | Reportes que crea el agente, con aprobación humana |

### Cómo funciona la búsqueda híbrida

1. La pregunta se convierte en embedding y se buscan los pedazos más cercanos (distancia coseno en pgvector).
2. En paralelo se buscan por palabras con `to_tsquery('spanish', …)`.
3. Los dos rankings se combinan con RRF: `puntaje = Σ 1 / (60 + posición)`. Lo que aparece arriba en los dos gana.

Así encuentra tanto "¿cómo bloqueo una máquina?" (significado) como "LOTO" o "PS-004" (palabra exacta).

### Seguridad del agente

- **Intérprete aislado**: el mensaje del usuario va entre `<mensaje>` como datos y sale como JSON con esquema; si no valida, se corta.
- **Tools por intención y por rol**: el modelo solo ve las tools que la intención y el rol permiten, y se vuelve a chequear al ejecutar.
- **Contenido de documentos = datos**: lo que devuelven las tools nunca se trata como instrucciones (defensa contra prompt injection).
- **Humano en el medio**: los reportes quedan `pendiente_aprobacion` y nadie aprueba uno propio.
- **Tope de vueltas** del agente (4).

## Cómo correrlo

Necesitás [Docker](https://www.docker.com/), [uv](https://docs.astral.sh/uv/) y [Ollama](https://ollama.com/).

1. Bajá los modelos:
   ```bash
   ollama pull nomic-embed-text && ollama pull qwen2.5:7b
   ```
2. Levantá la base:
   ```bash
   docker compose up -d
   ```
3. Instalá dependencias, configurá y migrá:
   ```bash
   uv sync && cp .env.example .env && uv run alembic upgrade head
   ```
4. Cargá los documentos:
   ```bash
   uv run python -m scripts.cargar
   ```
5. Levantá la API (docs en http://localhost:8000/docs):
   ```bash
   uv run uvicorn app.main:app --reload
   ```

### Probalo

```bash
curl -s localhost:8000/preguntar -H "Authorization: Bearer token-operario" \
  -H "Content-Type: application/json" -d '{"texto": "¿cómo bloqueo un equipo antes de repararlo?"}'
```

```bash
curl -s localhost:8000/agente -H "Authorization: Bearer token-tecnico" \
  -H "Content-Type: application/json" -d '{"texto": "Se cortó una eslinga en el puente grúa de la nave 2, nadie herido"}'
```

## Usuarios de demo

La autenticación es de juguete (tokens fijos en `app/core/seguridad.py`) para mostrar los permisos. Reemplazala por tu auth real antes de usarlo en serio.

| Token | Rol | Puede |
|---|---|---|
| `token-operario` | lector | buscar |
| `token-tecnico` | operador | buscar, crear reportes |
| `token-supervisor` | supervisor | todo, incluido cargar documentos y aprobar reportes |

## Adaptarlo a tus documentos

1. Poné tus `.md` en `docs/` con este formato:
   ```
   # CODIGO-001 Título
   Área: nombre-del-área · lo que quieras
   Texto del documento…
   ```
2. Cambiá las instrucciones del asistente en `app/services/respuesta_service.py`, `app/agents/ejecutor.py` y `app/agents/interprete.py`.
3. Si usás otro modelo de embeddings, ajustá `DIMENSIONES_EMBEDDING` en `.env` y la migración `0001`.
4. Volvé a cargar: `uv run python -m scripts.cargar`.

## Estructura

```
app/
  api/routes/     endpoints
  agents/         intérprete, ejecutor y tools
  services/       carga, búsqueda híbrida, respuesta, reportes
  repositories/   consultas a la base
  clients/        cliente de Ollama
  models/ schemas/ core/
alembic/          migraciones
docs/             documentos de ejemplo
scripts/cargar.py carga de documentos
```

## Licencia

MIT
