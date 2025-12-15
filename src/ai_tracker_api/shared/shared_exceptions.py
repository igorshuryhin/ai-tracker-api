from fastapi import status
from ai_tracker_api.shared.enums import SharedExceptionCode
from ai_tracker_api.shared.exceptions import APIException


class AccessForbiddenException(Exception):
    def __init__(self):
        super().__init__("Access forbidden")


class OpenAIException(Exception):
    def __init__(self):
        super().__init__("No response from OpenAI")


class APIAccessForbiddenException(APIException):
    def __init__(self):
        super().__init__(
            code=SharedExceptionCode.ACCESS_FORBIDDEN,
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Access forbidden",
        )


class APIOpenAIException(APIException):
    def __init__(self):
        super().__init__(
            code=SharedExceptionCode.NO_RESPONSE_FROM_OPENAI,
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="No response from OpenAI",
        )
