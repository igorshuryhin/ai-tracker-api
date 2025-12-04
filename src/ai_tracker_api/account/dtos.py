from typing import Literal
from pydantic import BaseModel
from datetime import datetime

from ai_tracker_api.account.enums import AccountExceptionCode
from ai_tracker_api.shared.exceptions import ExceptionDto
from ai_tracker_api.shared.pagination import PaginatedResponse


class AccountDto(BaseModel):
    id: str
    name: str
    type: str
    balance: float
    institution: str
    userId: str
    createdAt: datetime
    updatedAt: datetime


class AccountNotFoundExceptionDto(
    ExceptionDto[Literal[AccountExceptionCode.ACCOUNT_NOT_FOUND]]
):
    pass


class AccountPaginatedResponse(PaginatedResponse[AccountDto]):
    pass
