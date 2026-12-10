from datetime import date

from pydantic import BaseModel


class BookingsDateSchema(BaseModel):
    checkin: date
    checkout: date