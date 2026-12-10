import pytest

from clients.auth.authentication_client import AuthenticationClient, get_auth_client


@pytest.fixture
def auth_client() -> AuthenticationClient:
    """Клиент для выполнения запросов авторизации."""

    client = get_auth_client()

    yield client

    client.client.close()