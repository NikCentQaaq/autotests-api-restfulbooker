from typing import Any

from httpx import Client, Response, QueryParams, URL


# задаем интерфейс для инициализации всех последующих клиентов
class APIClient:
    def __init__(self, client: Client):
        """
        Базовый API клиент, принимающий объект httpx.Client.

        :param client: экземпляр httpx.Client для выполнения HTTP-запросов
        """
        self.client = client




    def get(self, url: URL | str, params: dict[str, Any] | None = None) -> Response:

        return self.client.get(url, params=params)



    def post(
        self,
        url: URL | str,
        json: Any | None = None,
        params: dict[str, Any] | None = None
    ) -> Response:

        return self.client.post(
            url,
            json=json,
            params=params
        )


    def put(
        self,
        url: URL | str,
        json: Any
    ) -> Response:

        return self.client.put(url, json=json)


    def patch(
        self,
        url: URL | str,
        json: Any
    ) -> Response:

        return self.client.patch(url, json=json)



    def delete(self, url: URL | str) -> Response:

        return self.client.delete(url)