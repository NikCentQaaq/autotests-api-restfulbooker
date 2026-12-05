from typing import Self

from pydantic import BaseModel, HttpUrl, DirectoryPath
from pydantic_settings import BaseSettings, SettingsConfigDict


class HTTPClientConfig(BaseModel):
    url: HttpUrl
    timeout: float

    # свойство конвертации тип url в str, которую можно использовать
    @property
    def client_url(self) -> str:
        return str(self.url)




class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        extra='allow',  # Разрешаем дополнительные переменные (для CI-CD)
        env_file=".env",  # Указываем, из какого файла читать настройки
        env_file_encoding="utf-8",  # Указываем кодировку файла
        env_nested_delimiter=".",  # Указываем разделитель для вложенных переменных
    )

    http_client: HTTPClientConfig




settings = Settings()
