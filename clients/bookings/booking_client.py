from httpx import Response
from clients.api_client import APIClient
from clients.bookings.booking_schema import BookingsNameSchema, BookingsDateSchema, BookingInfoSchema, \
    RequestPatchSchema, RequestBookingSchema


class BookingsClient(APIClient):
    """
    Клиент для работы с /booking
    """

    def get_all_bookings(self) -> Response:

        return self.get('/booking')


    def get_bookings_by_name(self, query_name: BookingsNameSchema) -> Response:

        return self.get('/booking', params=query_name.model_dump())


    def get_bookings_by_date(self, query_date: BookingsDateSchema) -> Response:

        return self.get('/booking', params=query_date.model_dump(mode='json'))



    def get_booking_by_id(self, id: int) -> Response:
        return self.get(f'/booking/{id}')




    def create_booking(self, request: RequestBookingSchema) -> Response:

        return self.post('/booking', json=request.model_dump(mode='json'))



    def update_booking(self, id:int, request: RequestBookingSchema) -> Response:

        return self.put(f'/booking/{id}', json=request.model_dump(mode='json'))

    def patch_update_booking(self, id: int, request: RequestPatchSchema) -> Response:

        return self.patch(f'/booking/{id}', json=request.model_dump(exclude_none=True, mode='json'))
                                                                  #исключить поля none

    def delete_booking(self, id: int) -> Response:
        return self.delete(f'/booking/{id}')
