
from datetime import date

from pydantic import BaseModel, Field, RootModel

from tools.faker import fake


# ---------- Общие схемы ----------

class BookingsNameSchema(BaseModel):
    firstname: str
    lastname: str


class BookingsDateSchema(BaseModel):
    checkin: date
    checkout: date


# ---------- GET ----------

class BookingIdSchema(BaseModel):
    bookingid: int


class ResponseGetBookingsIdsSchema(RootModel[list[BookingIdSchema]]):
    pass


# ---------- POST / PUT ----------

class RequestBookingSchema(BaseModel):
    firstname: str = Field(default_factory=fake.firstname)
    lastname: str = Field(default_factory=fake.lastname)
    totalprice: int = Field(default_factory=fake.totalprice)
    depositpaid: bool = Field(default_factory=fake.depositpaid)
    bookingdates: BookingsDateSchema = Field(default_factory=fake.booking_dates)
    additionalneeds: str = Field(default_factory=fake.additionalneeds)


# ---------- PATCH ----------

class RequestPatchSchema(BaseModel):
    firstname: str | None = None
    lastname: str | None = None
    totalprice: int | None = None
    depositpaid: bool | None = None
    bookingdates: BookingsDateSchema | None = None
    additionalneeds: str | None = None


# ---------- Response ----------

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
