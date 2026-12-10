from typing import Any


def assert_status_code(actual: int, expected: int):

    assert actual == expected, (
        f'Неверный статус-код'
        f'Ожидался: {expected}. '
        f'Актуальный: {actual}'
    )


def assert_equal(actual: Any, expected: Any, name: str):

    assert actual == expected, (
        f'Некорректное значение поля: "{name}"'
        f'Ожидалось: {expected}'
        f'Актуальное: {actual}'
    )



def assert_is_true(actual: Any, name: str):

    assert actual, (
        f'Некорректное значение поля: "{name}". '
        f'Ожидалось значение true, но получено: {actual}'
    )

