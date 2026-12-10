from datetime import date, timedelta
from faker import Faker

from clients.bookings.booking_date_schema import BookingsDateSchema


class Fake:


    def __init__(self, faker: Faker):
        """
        :param faker: Экземпляр класса Faker, который будет использоваться для генерации данных.
        """
        self.faker = faker



    def password(self) -> str:
        return self.faker.password()


    def username(self) -> str:
        return self.faker.user_name()


    def firstname(self) -> str:
        return self.faker.first_name()

    def lastname(self) -> str:
        return self.faker.last_name()

    def checkin(self) -> date:
        return self.faker.date_between(
            start_date="today",
            end_date="+30d"
        )

    def checkout(self, checkin: date) -> date:
        return checkin + timedelta(
            days=self.faker.random_int(min=1, max=28)
        )


    def totalprice(self) -> int:
        return self.faker.random_int(min=2000, max=90000)


    def depositpaid(self) -> bool:
        return self.faker.boolean()

    def additionalneeds(self) -> str:
        return self.faker.random_element(
            elements=("Breakfast", "Extra pillows", "Late checkout")
        )


# зависимость дат
    def booking_dates(self) -> BookingsDateSchema:
        checkin = self.checkin()
        checkout = self.checkout(checkin)

        return BookingsDateSchema(
            checkin=checkin,
            checkout=checkout,
        )




fake = Fake(faker=Faker())