import pytest
from clients.auth.auth_schema import LoginRequestSchema
from clients.bookings.bookings_builder import get_public_bookings_client, get_private_bookings_client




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











