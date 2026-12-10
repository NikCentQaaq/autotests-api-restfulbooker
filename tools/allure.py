from enum import StrEnum


class AllureEpic(StrEnum):
    EPIC = 'API-тестирование Restful Booker'


class AllureFeature(StrEnum):
    AUTH = "Аутентификация"
    BOOKING = "Бронирования"


class AllureStory(StrEnum):
    AUTH_SUCCESS = "Успешная авторизация"

    GET_ALL_BOOKINGS = "Получение списка бронирований"
    GET_BOOKINGS_BY_NAME = "Поиск бронирования по имени"
    GET_BOOKINGS_BY_DATE = "Поиск бронирования по датам"
    GET_BOOKING_BY_ID = "Получение бронирования по ID"
    CREATE_BOOKING = "Создание бронирования"
    UPDATE_BOOKING = "Полное обновление бронирования"
    PATCH_BOOKING = "Частичное обновление бронирования"
    DELETE_BOOKING = "Удаление бронирования"

