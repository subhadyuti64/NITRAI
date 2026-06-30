from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # --------------------------
    # OpenAI
    # --------------------------
    OPENAI_API_KEY: str

    # --------------------------
    # LLM
    # --------------------------
    LLM_MODEL: str

    # --------------------------
    # Embeddings
    # --------------------------
    EMBEDDING_MODEL: str

    # --------------------------
    # FastAPI
    # --------------------------
    HOST: str
    PORT: int

    # --------------------------
    # Streamlit
    # --------------------------
    STREAMLIT_SERVER_PORT: int

    # --------------------------
    # Database
    # --------------------------
    DATABASE_URL: str

    # --------------------------
    # Chroma
    # --------------------------
    CHROMA_DB_PATH: str

    # --------------------------
    # Logging
    # --------------------------
    LOG_LEVEL: str

    # --------------------------
    # Authentication
    # --------------------------
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    # --------------------------
    # Web Crawler
    # --------------------------
    BASE_URL: str
    USER_AGENT: str
    MAX_CRAWL_DEPTH: int
    REQUEST_TIMEOUT: int

    # --------------------------
    # Text Chunking
    # --------------------------
    CHUNK_SIZE: int
    CHUNK_OVERLAP: int

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )


settings = Settings()