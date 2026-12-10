from typing import Any

import allure

from tools.logger import get_logger

logger = get_logger('BASE_ASSERTIONS')


@allure.step('Проверка, что статус-код ответа равен {expected}')
def assert_status_code(actual: int, expected: int):

    logger.info(f'Проверка, что статус-код ответа равен {expected}')

    assert actual == expected, (
        f'Неверный статус-код'
        f'Ожидался: {expected}. '
        f'Актуальный: {actual}'
    )

@allure.step('Проверка, что поле {name} содержит значение {expected}')
def assert_equal(actual: Any, expected: Any, name: str):

    logger.info(f'Проверка, что поле {name} содержит значение {expected}')

    assert actual == expected, (
        f'Некорректное значение поля: "{name}"'
        f'Ожидалось: {expected}'
        f'Актуальное: {actual}'
    )


@allure.step('Проверка, что поле {name} непустое')
def assert_is_true(actual: Any, name: str):

    logger.info(f'Проверка, что поле {name} непустое')

    assert actual, (
        f'Некорректное значение поля: "{name}". '
        f'Ожидалось значение true, но получено: {actual}'
    )

