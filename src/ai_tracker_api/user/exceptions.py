from fastapi import status
from ai_tracker_api.user.enums import UserExceptionCode
from ai_tracker_api.shared.exceptions import APIException


class UserNotFoundException(Exception):
    def __init__(self):
        super().__init__("User not found")


class UserAlreadyExistsException(Exception):
    def __init__(self):
        super().__init__("User already exists")


class APIUserNotFoundException(APIException):
    def __init__(self):
        super().__init__(
            code=UserExceptionCode.USER_NOT_FOUND,
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )


class APIUserAlreadyExistsException(APIException):
    def __init__(self):
        super().__init__(
            code=UserExceptionCode.USER_ALREADY_EXISTS,
            status_code=status.HTTP_409_CONFLICT,
            detail="User already exists",
        )
