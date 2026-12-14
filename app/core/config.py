import os
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path.cwd()
print(ROOT_DIR)
load_dotenv(ROOT_DIR / ".env")


class Settings:
    azure_project_endpoint: str | None = os.getenv("AZURE_PROJECT_ENDPOINT", None)
    azure_openai_endpoint: str | None = os.getenv("AZURE_OPENAI_ENDPOINT", None)
    azure_api_key: str | None = os.getenv("AZURE_API_KEY", None)

    def __init__(self):
        for attribute in self.__annotations__:
            value = getattr(self, attribute)
        
            if value is None or not value.strip():
                raise ValueError(f"{attribute} is missing!")

settings = Settings()

    