import allure

from clients.bookings.booking_schema import BookingInfoSchema, ResponseGetBookingsIdsSchema, RequestBookingSchema, \
    RequestPatchSchema, ResponseCreateBookingSchema
from tools.asserts.base import assert_equal
from tools.logger import get_logger

logger = get_logger('BOOKING_ASSERTIONS')


@allure.step("Проверка значения полей бронирования")
def assert_booking(actual, expected):
    """
    Проверяет соответствия полей бронирования ожидаемому.
    """

    logger.info("Проверка значения полей бронирования")

    assert_equal(actual.firstname, expected.firstname, "firstname")
    assert_equal(actual.lastname, expected.lastname, "lastname")
    assert_equal(actual.totalprice, expected.totalprice, "totalprice")
    assert_equal(actual.depositpaid, expected.depositpaid, "depositpaid")
    assert_equal(actual.bookingdates.checkin, expected.bookingdates.checkin, "checkin")
    assert_equal(actual.bookingdates.checkout, expected.bookingdates.checkout, "checkout")
    assert_equal(actual.additionalneeds, expected.additionalneeds,"additionalneeds")







# ---------- POST /booking ----------

@allure.step("Проверка ответа на создание бронирования")
def assert_create_booking_response(request: RequestBookingSchema, response: ResponseCreateBookingSchema):

    logger.info("Проверка ответа на создание бронирования")

    assert_booking(
        actual=response.booking,
        expected=request
    )



    assert response.bookingid is not None, "Идентификатор бронирования не должен быть None"
    assert response.bookingid > 0, "Идентификатор бронирования должен быть больше 0"



# ---------- GET /booking ----------

@allure.step("Проверка ответа на получение списка бронирований")
def assert_get_bookings_response(response: ResponseGetBookingsIdsSchema, expected_booking_ids: list[int]):
     """
    Проверяет, что список бронирований содержит ожидаемые идентификаторы.
    Проверка наличия созданных бронирований,
    а не полное совпадение списков, поскольку в системе
    """
     logger.info("Проверка ответа на получение списка бронирований")


     actual_booking_ids = [
         booking.bookingid for booking in response.root
     ]

     for booking_id in expected_booking_ids:
         assert booking_id in actual_booking_ids,  f"Бронирование с идентификатором {booking_id} не найдено в списке"




# ---------- PUT /booking/{id} ----------
@allure.step("Проверка ответа на полное обновление бронирования")
def assert_update_booking_response(request: RequestBookingSchema, response: BookingInfoSchema):
    """
    Проверка, что ответ на полное обновление бронирования
    соответствует данным из PUT-запроса.
    """

    logger.info("Проверка ответа на полное обновление бронирования")
    assert_booking(actual=response, expected=request)



# ---------- PATCH /booking/{id} ----------

@allure.step("Проверка ответа на частичное обновление бронирования")
def assert_partial_update_booking_response(request: RequestPatchSchema, response: BookingInfoSchema):
    """
    Проверяет только те поля бронирования,
    которые были переданы в PATCH-запросе.

    Если поле не передавалось в запросе,
    его значение не проверяется.
    """

    logger.info("Проверка ответа на частичное обновление бронирования")

    if request.firstname is not None:
        assert_equal(response.firstname, request.firstname, "firstname")

    if request.lastname is not None:
        assert_equal(response.lastname, request.lastname, "lastname")

    if request.totalprice is not None:
        assert_equal(response.totalprice, request.totalprice, "totalprice")

    if request.depositpaid is not None:
        assert_equal(response.depositpaid, request.depositpaid, "depositpaid")

    if request.bookingdates is not None:
        assert_equal(
            response.bookingdates.checkin,
            request.bookingdates.checkin,
            "checkin"
        )
        assert_equal(
            response.bookingdates.checkout,
            request.bookingdates.checkout,
            "checkout"
        )

    if request.additionalneeds is not None:
        assert_equal(
            response.additionalneeds,
            request.additionalneeds,
            "additionalneeds"
        )

