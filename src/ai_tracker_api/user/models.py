from dataclasses import dataclass
from datetime import datetime
from ai_tracker_api.account.models import AccountResult
from ai_tracker_api.category.models import CategoryResult
from ai_tracker_api.transaction.models import TransactionResult
from typing import List


@dataclass
class CreateUserData:
    firstName: str
    lastName: str
    email: str


@dataclass
class UserResult:
    id: str
    firstName: str
    lastName: str
    email: str
    createdAt: datetime
    updatedAt: datetime


@dataclass
class UserWithRelations:
    id: str
    firstName: str
    lastName: str
    email: str
    createdAt: datetime
    updatedAt: datetime
    accounts: List[AccountResult]
    categories: List[CategoryResult]
    transactions: List[TransactionResult]


@dataclass
class FullUserResult:
    user: UserWithRelations
