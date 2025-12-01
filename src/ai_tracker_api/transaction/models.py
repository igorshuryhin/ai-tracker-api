from dataclasses import dataclass
from datetime import datetime


@dataclass
class CreateTransactionData:
    date: datetime
    amount: float
    description: str
    descriptionPrettified: str | None
    merchant: str | None
    accountId: str
    categoryId: str | None
    userId: str


@dataclass
class UpdateTransactionData:
    date: datetime | None = None
    amount: float | None = None
    description: str | None = None
    descriptionPrettified: str | None = None
    merchant: str | None = None
    accountId: str | None = None
    categoryId: str | None = None


@dataclass
class TransactionResult:
    id: str
    date: datetime
    amount: float
    description: str
    descriptionPrettified: str | None
    merchant: str | None
    accountId: str
    categoryId: str | None
    userId: str
    createdAt: datetime
    updatedAt: datetime
