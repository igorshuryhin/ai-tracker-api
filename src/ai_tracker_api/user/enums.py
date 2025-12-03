from enum import Enum


class UserExceptionCode(Enum):
    USER_NOT_FOUND = "user-not-found"
    USER_ALREADY_EXISTS = "user-already-exists"
