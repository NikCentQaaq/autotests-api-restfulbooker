from httpx import Response

from clients.api_client import APIClient
from clients.auth.auth_schema import LoginRequestSchema


class AuthenticationClient(APIClient):
    """
    Клиент для работы с /auth
    """


    def login_api(self, request: LoginRequestSchema) -> Response:
        """
        Метод выполняет аутентификацию пользователя.
        :param request: Словарь с email и password.
        :return: Ответ от сервера в виде объекта httpx.Response
        """

        return self.post('/auth', json=request.model_dump())


