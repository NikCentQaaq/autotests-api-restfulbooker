from clients.bookings.booking_client import BookingsClient
from clients.auth.auth_schema import LoginRequestSchema
from clients.client_builder import get_http_client
from clients.private_builder import get_private_client


def get_public_bookings_client() -> BookingsClient:
    return BookingsClient(client=get_http_client())


def get_private_bookings_client(user: LoginRequestSchema) -> BookingsClient:
    return BookingsClient(client=get_private_client(user))