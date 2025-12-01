from dataclasses import dataclass
from datetime import datetime


@dataclass
class CreateUserData:
    firstName: str
    lastName: str
    email: str


@dataclass
class UpdateUserData:
    firstName: str | None = None
    lastName: str | None = None
    email: str | None = None


@dataclass
class UserResult:
    id: str
    firstName: str
    lastName: str
    email: str
    createdAt: datetime
    updatedAt: datetime
