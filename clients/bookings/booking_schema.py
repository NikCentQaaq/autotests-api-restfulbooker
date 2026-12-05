from datetime import date

from pydantic import BaseModel, RootModel


class BookingsNameSchema(BaseModel):
    firstname: str
    lastname: str


class BookingsDateSchema(BaseModel):
    checkin: date
    checkout: date


class BookingIdSchema(BaseModel):
    bookingid: int

class ResponseGetBookingsIdsSchema(RootModel[list[BookingIdSchema]]):
    pass


class BookingInfoSchema(BaseModel):
    firstname: str
    lastname: str
    totalprice: int
    depositpaid: bool
    bookingdates: BookingsDateSchema
    additionalneeds: str



class ResponseCreateBookingSchema(BaseModel):
    bookingid: int
    booking: BookingInfoSchema



class RequestPatchSchema(BaseModel):
    firstname: str | None = None
    lastname: str | None = None
    totalprice: int| None = None
    depositpaid: bool| None = None
    bookingdates: BookingsDateSchema | None = None
    additionalneeds: str | None = None




