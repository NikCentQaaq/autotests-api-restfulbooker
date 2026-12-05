from httpx import Client

from clients.auth.auth_schema import LoginRequestSchema
from clients.auth.authentication_client import get_auth_client
from config import settings


def get_private_client(user: LoginRequestSchema) -> Client:

    auth_client = get_auth_client()

    login_request = LoginRequestSchema()
    login_response = auth_client.login(login_request)

    return Client(
        timeout=settings.http_client.timeout,
        base_url=settings.http_client.client_url,
        cookies={"token": login_response.token}
    )


