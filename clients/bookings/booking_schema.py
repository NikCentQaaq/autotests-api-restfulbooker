from datetime import date

from pydantic import BaseModel, RootModel, Field

from tools.faker import fake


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



class RequestPatchSchema(BaseModel):
    firstname: str | None = None
    lastname: str | None = None
    totalprice: int| None = None
    depositpaid: bool| None = None
    bookingdates: BookingsDateSchema | None = None
    additionalneeds: str | None = None




class CreateDateSchema(BaseModel):
    checkin: date = Field(default_factory=fake.checkin())
    checkout: date = Field(default_factory=fake.checkout())


class RequestCreateBookingSchema(BaseModel):
    firstname: str = Field(default_factory=fake.firstname())
    lastname: str = Field(default_factory=fake.lastname())
    totalprice: int = Field(default_factory=fake.totalprice())
    depositpaid: bool = Field(default_factory=fake.depositpaid())
    bookingdates: CreateDateSchema
    additionalneeds: str = Field(default_factory=fake.additionalneeds())



class ResponseCreateBookingSchema(BaseModel):
    bookingid: int
    booking: BookingInfoSchema



