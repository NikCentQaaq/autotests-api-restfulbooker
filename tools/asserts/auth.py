import allure

from tools.asserts.base import assert_is_true
from tools.logger import get_logger

logger = get_logger("AUTHENTICATION_ASSERTIONS")


@allure.step("Проверка ответа на авторизацию")
def assert_auth_response(response):
    """
    Проверяет успешную авторизацию и получение токена.
    """

    logger.info("Проверка ответа на авторизацию")

    assert_is_true(bool(response.token),"token")