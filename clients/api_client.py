from typing import Any

import allure
from httpx import Client, Response, QueryParams, URL



# задаем интерфейс для инициализации всех последующих клиентов
class APIClient:
    def __init__(self, client: Client):
        """
        Базовый API клиент, принимающий объект httpx.Client.

        :param client: экземпляр httpx.Client для выполнения HTTP-запросов
        """
        self.client = client

    @allure.step('Выполнить GET-запрос по адресу: {url}')
    def get(self, url: URL | str, params: dict[str, Any] | None = None) -> Response:

        return self.client.get(url, params=params)

    @allure.step('Выполнить POST-запрос по адресу: {url}')
    def  post(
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

    @allure.step('Выполнить PUT-запрос по адресу: {url}')
    def put(
        self,
        url: URL | str,
        json: Any
    ) -> Response:

        return self.client.put(url, json=json)

    @allure.step('Выполнить PATCH-запрос по адресу: {url}')
    def patch(
        self,
        url: URL | str,
        json: Any
    ) -> Response:

        return self.client.patch(url, json=json)

    @allure.step('Выполнить DELETE-запрос по адресу: {url}')
    def delete(self, url: URL | str) -> Response:

        return self.client.delete(url)