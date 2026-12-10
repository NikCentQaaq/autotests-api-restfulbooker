import allure

from tools.asserts.base import assert_is_true


@allure.step("Проверить ответ на авторизацию")
def assert_auth_response(response):
    """
    Проверяет успешную авторизацию и получение токена.
    """

    assert_is_true(bool(response.token),"token")