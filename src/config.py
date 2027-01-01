import os
from dataclasses import dataclass, field
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:

    api_key: str = field(
        default_factory=lambda: os.getenv(
            "GEMINI_API_KEY", ""
        ),
        repr=False
    )

    model: str = field(
        default_factory=lambda: os.getenv(
            "GEMINI_MODEL",
            "gemini-flash-latest"
        )
    )

    max_iterations: int = field(
        default_factory=lambda: int(
            os.getenv("MAX_ITERATIONS", "2")
        )
    )

    quality_threshold: int = field(
        default_factory=lambda: int(
            os.getenv("QUALITY_THRESHOLD", "80")
        )
    )

    embedding_model: str = "all-MiniLM-L6-v2"

    chunk_size: int = 180
    chunk_overlap: int = 35
    max_retries: int = 4

    db_path: str = field(
        default_factory=lambda: os.getenv(
            "DB_PATH",
            "nexusai_memory.db"
        )
    )

    def validate(self):

        if not self.api_key:
            raise ValueError(
                "GEMINI_API_KEY is missing."
            )

        if not 0 <= self.quality_threshold <= 100:
            raise ValueError(
                "Invalid quality threshold."
            )

        if self.max_iterations < 1:
            raise ValueError(
                "At least one iteration is required."
            )

        return self


settings = Settings()
