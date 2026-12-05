import pytest
from pydantic import BaseModel
from clients.auth.auth_schema import LoginRequestSchema, LoginResponseSchema
from clients.auth.authentication_client import AuthenticationClient
from clients.client_builder import get_http_client


class UserFixture(BaseModel):
    request: LoginRequestSchema
    response: LoginResponseSchema


    @property
    def username(self) -> str:
        return self.request.username

    @property
    def password(self) -> str:
        return self.request.password

    def auth_user(self) -> LoginRequestSchema:
        return LoginRequestSchema(username=self.username, password=self.password)




@pytest.fixture
def function_user() -> UserFixture:
    http_client = get_http_client()
    auth_client = AuthenticationClient(http_client)

    try:
        request = LoginRequestSchema()
        response = auth_client.login(request)

        return UserFixture(response=response, request=request)

    finally:
        http_client.close()




