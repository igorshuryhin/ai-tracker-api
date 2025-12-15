from typing import Literal
from pydantic import BaseModel
from datetime import datetime

from ai_tracker_api.shared.exceptions import ExceptionDto
from ai_tracker_api.transaction.enums import TransactionExceptionCode
from ai_tracker_api.shared.pagination import PaginatedResponse


class TrnasactionCategoryDto(BaseModel):
    id: str
    name: str


class TrnasactionAccountDto(BaseModel):
    id: str
    name: str
    type: str


class TransactionDto(BaseModel):
    id: str
    date: datetime
    amount: float
    description: str | None
    descriptionPrettified: str | None
    merchant: str | None
    userId: str
    createdAt: datetime
    updatedAt: datetime
    account: TrnasactionAccountDto
    category: TrnasactionCategoryDto | None


class TransactionNotFoundExceptionDto(
    ExceptionDto[Literal[TransactionExceptionCode.TRANSACTION_NOT_FOUND]]
):
    pass


class TransactionAlreadyExistsExceptionDto(
    ExceptionDto[Literal[TransactionExceptionCode.TRANSACTION_NOT_FOUND]]
):
    pass


class TransactionPaginatedResponse(PaginatedResponse[TransactionDto]):
    pass


class AnalyzedTransactionDto(BaseModel):
    date: datetime
    amount: float
    description: str
    descriptionPrettified: str
    merchant: str
    categoryId: str
    category: str
    isUncertain: bool
    accountId: str
    userId: str
