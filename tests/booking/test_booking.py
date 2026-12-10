
from datetime import timedelta
from http import HTTPStatus

import allure

from clients.bookings.booking_client import BookingsClient
from clients.bookings.booking_date_schema import BookingsDateSchema
from clients.bookings.booking_schema import (
    ResponseGetBookingsIdsSchema,
    BookingsNameSchema,
    ResponseCreateBookingSchema,
    BookingInfoSchema,
    RequestBookingSchema,
    RequestPatchSchema,
)
from tools.allure import AllureFeature, AllureStory, AllureEpic
from tools.asserts.base import assert_status_code
from tools.asserts.booking import (
    assert_booking,
    assert_create_booking_response,
    assert_update_booking_response,
    assert_partial_update_booking_response,
    assert_get_bookings_response,
)
from tools.faker import fake


@allure.epic(AllureEpic.EPIC)
@allure.feature(AllureFeature.BOOKING)
class TestBooking:

    @allure.story(AllureStory.GET_ALL_BOOKINGS)
    @allure.title("Получение списка ID всех бронирований")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_all_booking(self, public_booking_client: BookingsClient):

        response = public_booking_client.get_all_bookings()

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = ResponseGetBookingsIdsSchema.model_validate(response.json())

        assert isinstance(response_data.root, list)

        for booking in response_data.root:
            assert booking.bookingid > 0

    @allure.story(AllureStory.GET_BOOKINGS_BY_NAME)
    @allure.title("Поиск бронирования по имени и фамилии")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_booking_by_name(
        self,
        public_booking_client: BookingsClient,
        created_booking: ResponseCreateBookingSchema,
    ):

        request = BookingsNameSchema(
            firstname=created_booking.booking.firstname,
            lastname=created_booking.booking.lastname,
        )
        response = public_booking_client.get_bookings_by_name(request)

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = ResponseGetBookingsIdsSchema.model_validate(response.json())

        assert_get_bookings_response(
            response_data,
            expected_booking_ids=[created_booking.bookingid],
        )

    @allure.story(AllureStory.GET_BOOKINGS_BY_DATE)
    @allure.title("Поиск бронирования по диапазону дат")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_booking_by_date(
        self,
        public_booking_client: BookingsClient,
        created_booking: ResponseCreateBookingSchema,
    ):
        checkin = created_booking.booking.bookingdates.checkin
        checkout = created_booking.booking.bookingdates.checkout

        request = BookingsDateSchema(
            checkin=checkin - timedelta(days=1),
            checkout=checkout + timedelta(days=1),
        )

        response = public_booking_client.get_bookings_by_date(request)

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = ResponseGetBookingsIdsSchema.model_validate(response.json())

        booking_ids = [booking.bookingid for booking in response_data.root]

        assert created_booking.bookingid in booking_ids, (
            f"Созданное бронирование с ID {created_booking.bookingid} "
            f"не найдено при фильтрации по датам"
        )

    @allure.story(AllureStory.GET_BOOKING_BY_ID)
    @allure.title("Получение бронирования по ID")
    @allure.severity(allure.severity_level.NORMAL)
    def test_booking_by_id(
        self,
        public_booking_client: BookingsClient,
        created_booking: ResponseCreateBookingSchema,
    ):

        response = public_booking_client.get_booking_by_id(created_booking.bookingid)

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = BookingInfoSchema.model_validate(response.json())

        assert_booking(response_data, created_booking.booking)

    @allure.story(AllureStory.CREATE_BOOKING)
    @allure.title("Создание нового бронирования")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_booking(self, public_booking_client: BookingsClient):

        request = RequestBookingSchema()

        response = public_booking_client.create_booking(request)

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = ResponseCreateBookingSchema.model_validate(response.json())

        assert_create_booking_response(request, response_data)

    @allure.story(AllureStory.UPDATE_BOOKING)
    @allure.title("Полное обновление бронирования")
    @allure.severity(allure.severity_level.NORMAL)
    def test_update_booking(
        self,
        private_booking_client: BookingsClient,
        created_booking: ResponseCreateBookingSchema,
    ):

        request = RequestBookingSchema()

        response = private_booking_client.update_booking(
            id=created_booking.bookingid,
            request=request,
        )
        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = BookingInfoSchema.model_validate(response.json())

        assert_update_booking_response(request, response_data)

    @allure.story(AllureStory.PATCH_BOOKING)
    @allure.title("Частичное обновление бронирования")
    @allure.severity(allure.severity_level.NORMAL)
    def test_patch_booking(
        self,
        private_booking_client: BookingsClient,
        created_booking: ResponseCreateBookingSchema,
    ):

        request = RequestPatchSchema(firstname=fake.firstname())

        response = private_booking_client.patch_update_booking(
            id=created_booking.bookingid,
            request=request,
        )

        assert_status_code(response.status_code, HTTPStatus.OK)

        response_data = BookingInfoSchema.model_validate(response.json())
        assert_partial_update_booking_response(request, response_data)

    @allure.story(AllureStory.DELETE_BOOKING)
    @allure.title("Удаление бронирования")
    @allure.severity(allure.severity_level.NORMAL)
    def test_delete_booking(
        self,
        private_booking_client: BookingsClient,
        created_booking: ResponseCreateBookingSchema,
    ):

        response = private_booking_client.delete_booking(id=created_booking.bookingid)

        assert_status_code(response.status_code, HTTPStatus.CREATED)

        response_get = private_booking_client.get_booking_by_id(
            id=created_booking.bookingid,
        )
        assert_status_code(response_get.status_code, HTTPStatus.NOT_FOUND)
