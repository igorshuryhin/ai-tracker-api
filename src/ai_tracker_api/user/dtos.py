from pydantic import BaseModel
from datetime import datetime
from typing import List, Literal

from ai_tracker_api.account.dtos import AccountDto
from ai_tracker_api.category.dtos import CategoryDto
from ai_tracker_api.shared.exceptions import ExceptionDto
from ai_tracker_api.transaction.dtos import TransactionDto
from ai_tracker_api.user.enums import UserExceptionCode


class UserDto(BaseModel):
    id: str
    email: str
    firstName: str
    lastName: str
    createdAt: datetime
    updatedAt: datetime


class UserWithRelationsDto(BaseModel):
    id: str
    firstName: str
    lastName: str
    email: str
    createdAt: datetime
    updatedAt: datetime
    accounts: List[AccountDto]
    categories: List[CategoryDto]
    transactions: List[TransactionDto]


class FullUserDto(BaseModel):
    user: UserWithRelationsDto


class UserNotFoundExceptionDto(ExceptionDto[Literal[UserExceptionCode.USER_NOT_FOUND]]):
    pass


class UserAlreadyExistsExceptionDto(
    ExceptionDto[Literal[UserExceptionCode.USER_ALREADY_EXISTS]]
):
    pass
