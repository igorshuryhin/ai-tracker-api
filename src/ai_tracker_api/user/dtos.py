from pydantic import BaseModel
from datetime import datetime
from typing import List

from ai_tracker_api.account.dtos import AccountDto
from ai_tracker_api.category.dtos import CategoryDto
from ai_tracker_api.transaction.dtos import TransactionDto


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
