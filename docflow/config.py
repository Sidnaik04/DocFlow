from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "DocFlow"
    app_version: str = "0.1.0"
    debug: bool = True

    max_file_size_mb: int = 200

    allowed_extensions: set[str] = {
        ".pdf",
        ".docx",
        ".pptx",
        ".csv",
        ".xlsx",
        ".txt",
        ".md",
        ".html",
        ".json",
        ".xml",
        ".png",
        ".jpg",
        ".jpeg",
        ".avif",
    }

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
