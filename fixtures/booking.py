from http import HTTPStatus

import pytest
from clients.auth.auth_schema import LoginRequestSchema
from clients.bookings.booking_client import BookingsClient
from clients.bookings.booking_schema import ResponseCreateBookingSchema, BookingInfoSchema, RequestBookingSchema
from clients.bookings.bookings_builder import get_public_bookings_client, get_private_bookings_client
from tools.asserts.base import assert_status_code


@pytest.fixture
def public_booking_client():
    """Клиент для запросов, не требующих авторизации"""

    client = get_public_bookings_client()

    yield client

    client.client.close()



@pytest.fixture
def private_booking_client(function_user):
    """Клиент для запросов, требующих авторизации"""

    client = get_private_bookings_client(function_user.auth_user())

    yield client

    client.client.close()





@pytest.fixture
def created_booking(
    public_booking_client: BookingsClient,
    private_booking_client: BookingsClient,
) -> ResponseCreateBookingSchema:

    request = RequestBookingSchema()

    response = public_booking_client.create_booking(request)

    assert_status_code(response.status_code, HTTPStatus.OK)

    booking = ResponseCreateBookingSchema.model_validate(response.json())

    yield booking

    response_get = private_booking_client.get_booking_by_id(
        id=booking.bookingid
    )

    if response_get.status_code == HTTPStatus.OK:
        delete_response = private_booking_client.delete_booking(
            id=booking.bookingid
        )
        assert_status_code(delete_response.status_code, HTTPStatus.CREATED)






















