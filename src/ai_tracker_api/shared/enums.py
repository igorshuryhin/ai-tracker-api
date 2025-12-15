from enum import Enum


class SharedExceptionCode(Enum):
    ACCESS_FORBIDDEN = "access-forbidden"
    NO_RESPONSE_FROM_OPENAI = "no-response-from-openai"
