from datetime import date

from pydantic import BaseModel


class QueryBookingsNameSchema(BaseModel):
    firstname: str
    lastname: str


class BookingsDateSchema(BaseModel):
    checkin: date
    checkout: date


class BookingInfo(BaseModel):
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: BookingsDateSchema
    additionalneeds: str | None = None



class ResponseCreateBookingSchema(BaseModel):
    bookingid: int
    booking: BookingInfo



class RequestPatchSchema(BaseModel):
    firstname: str | None = None
    lastname: str | None = None
    totalprice: int| None = None
    depositpaid: bool| None = None
    bookingdates: BookingsDateSchema | None = None
    additionalneeds: str | None = None




