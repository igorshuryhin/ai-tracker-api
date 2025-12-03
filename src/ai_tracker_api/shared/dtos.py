from typing import Literal

from ai_tracker_api.shared.enums import SharedExceptionCode
from ai_tracker_api.shared.exceptions import ExceptionDto


class AccessForbiddenExceptionDto(
    ExceptionDto[Literal[SharedExceptionCode.ACCESS_FORBIDDEN]]
):
    pass
