from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    database_url: str = "postgresql+psycopg://rag:rag@localhost:5433/rag"
    ollama_url: str = "http://localhost:11434"
    modelo_embeddings: str = "nomic-embed-text"
    modelo_chat: str = "qwen2.5:7b"
    dimensiones_embedding: int = 768
    largo_maximo_pedazo: int = 500
    carpeta_docs: Path = Path(__file__).resolve().parents[2] / "docs"


settings = Settings()
