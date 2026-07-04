from dataclasses import dataclass, field

from faker import Faker

_faker = Faker()


@dataclass
class UserData:
    name: str = field(default_factory=lambda: _faker.first_name())
    email: str = field(default_factory=lambda: _faker.unique.email())
    password: str = field(default_factory=lambda: _faker.password(length=12))
    address: str = field(default_factory=lambda: _faker.street_address())
    city: str = field(default_factory=lambda: _faker.city())
    state: str = field(default_factory=lambda: _faker.state())
    zipcode: str = field(default_factory=lambda: _faker.zipcode())
    country: str = "United States"
    mobile: str = field(default_factory=lambda: _faker.msisdn()[:10])


def make_user() -> UserData:
    return UserData()
