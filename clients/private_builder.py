from httpx import Client

from clients.auth.auth_schema import LoginRequestSchema
from clients.auth.authentication_client import get_auth_client
from clients.event_hooks import log_request_event_hook, curl_event_hook, log_response_event_hook
from config import settings


def get_private_client(user: LoginRequestSchema) -> Client:
    auth_client = get_auth_client()

    try:
        login_response = auth_client.login(user)

        return Client(
            timeout=settings.http_client.timeout,
            base_url=settings.http_client.client_url,
            cookies={"token": login_response.token},
            event_hooks={
                'request': [log_request_event_hook, curl_event_hook],
                'response': [log_response_event_hook]
            }
        )

    finally:
        auth_client.client.close()


