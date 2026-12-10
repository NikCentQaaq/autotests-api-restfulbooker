from http import HTTPStatus

import allure

from clients.auth.auth_schema import LoginRequestSchema, LoginResponseSchema
from clients.auth.authentication_client import AuthenticationClient
from tools.allure import AllureEpic, AllureFeature, AllureStory
from tools.asserts.auth import assert_auth_response
from tools.asserts.base import assert_status_code

@allure.epic(AllureEpic.EPIC)
@allure.feature(AllureFeature.AUTH)
class TestAuth:

    @allure.title("Успешная авторизация с корректными учетными данными")
    @allure.story(AllureStory.AUTH_SUCCESS)
    def test_login(self, auth_client: AuthenticationClient):

        # default значения логина и пароля в схеме
        request = LoginRequestSchema()

        response = auth_client.login_api(request)

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = LoginResponseSchema.model_validate_json(response.text)

        assert_auth_response(response_data)

