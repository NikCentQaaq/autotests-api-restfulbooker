from httpx import Client

from config import settings


def get_http_client() -> Client:
    """
    Функция создаёт экземпляр httpx.Client с базовыми настройками.

    :return: Готовый к использованию объект httpx.Client.
    """

    return Client(
        base_url=settings.http_client.client_url,
        timeout=settings.http_client.timeout)