from dataclasses import dataclass
from datetime import datetime
from typing import List


@dataclass
class CreateTransactionData:
    date: datetime
    amount: float
    description: str | None
    descriptionPrettified: str | None
    merchant: str | None
    accountId: str
    categoryId: str | None
    userId: str


@dataclass
class CreaeteBulkTransactionData:
    transactions: List[CreateTransactionData]


@dataclass
class TransactionAccountResult:
    id: str
    name: str
    type: str


@dataclass
class TransactionCategoryResult:
    id: str
    name: str


@dataclass
class TransactionResult:
    id: str
    date: datetime
    amount: float
    description: str
    descriptionPrettified: str | None
    merchant: str | None
    userId: str
    createdAt: datetime
    updatedAt: datetime
    account: TransactionAccountResult
    category: TransactionCategoryResult | None


@dataclass
class DeleteTransactionsData:
    transactionIds: List[str]
    userId: str


@dataclass
class FilterTransaction:
    userId: str
    categoryIds: List[str] | None
    accountIds: List[str] | None
    dateFrom: datetime | None
    dateTo: datetime | None
    search: str | None


@dataclass
class AnalyzeTransactionData:
    date: datetime
    amount: float
    description: str | None
    descriptionPrettified: str | None
    merchant: str | None
    accountId: str
    category: str | None
    userId: str


@dataclass
class AnalyzeTransactions:
    transactions: List[AnalyzeTransactionData]
    userId: str
    accountId: str


@dataclass
class AnalyzedTransaction:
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
