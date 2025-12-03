from fastapi import status
from ai_tracker_api.shared.enums import SharedExceptionCode
from ai_tracker_api.shared.exceptions import APIException


class AccessForbiddenException(Exception):
    def __init__(self):
        super().__init__("Access forbidden")


class APIAccessForbiddenException(APIException):
    def __init__(self):
        super().__init__(
            code=SharedExceptionCode.ACCESS_FORBIDDEN,
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Access forbidden",
        )
