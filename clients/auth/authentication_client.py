from httpx import Response

from clients.api_client import APIClient
from clients.auth.auth_schema import LoginRequestSchema, LoginResponseSchema
from clients.client_builder import get_http_client


class AuthenticationClient(APIClient):
    """
    Клиент для работы с /auth
    """


    def login_api(self, request: LoginRequestSchema) -> Response:
        """
        Метод выполняет аутентификацию пользователя.
        :param request: Словарь с username и password.
        :return: Ответ от сервера в виде объекта httpx.Response
        """

        return self.post('/auth', json=request.model_dump())




    def login(self, request: LoginRequestSchema) -> LoginResponseSchema:
        response = self.login_api(request)

        # Инициализируем модель через валидацию JSON строки
        return LoginResponseSchema.model_validate_json(response.text)
                  # response.text возвращает ответ в виде строки.
                  # model_validate_json() парсит строку и создает ОБЪЕКТ МОДЕЛИ









def get_auth_client() -> AuthenticationClient:
    """
    Функция создаёт экземпляр AuthenticationClient с уже настроенным HTTP-клиентом.
    :return: Готовый к использованию AuthenticationClient.
    """

    return AuthenticationClient(client=get_http_client())


