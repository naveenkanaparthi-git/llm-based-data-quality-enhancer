from pydantic import BaseSettings, Field
from typing import List, Optional


class Settings(BaseSettings):
    # Application settings
    app_name: str = Field("Data Quality Enhancer", env="APP_NAME")
    debug: bool = Field(False, env="DEBUG")

    # LangChain settings
    langchain_api_key: str = Field(..., env="LANGCHAIN_API_KEY")

    # DuckDB settings
    duckdb_path: str = Field("data_quality_enhancer.db", env="DUCKDB_PATH")

    # Apache Beam settings
    beam_runner: str = Field("DirectRunner", env="BEAM_RUNNER")
    beam_temp_location: str = Field("/tmp", env="BEAM_TEMP_LOCATION")

    # FastAPI settings
    api_host: str = Field("0.0.0.0", env="API_HOST")
    api_port: int = Field(8000, env="API_PORT")

    # Data quality settings
    data_quality_rules: Optional[List[str]] = Field(
        default_factory=list, env="DATA_QUALITY_RULES"
    )

    # Logging settings
    log_level: str = Field("INFO", env="LOG_LEVEL")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
