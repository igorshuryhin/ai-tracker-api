from dataclasses import dataclass
from datetime import datetime
from ai_tracker_api.account.schemas import AccountType


@dataclass
class CreateAccountData:
    name: str
    type: AccountType
    institution: str
    balance: float
    userId: str


@dataclass
class AccountResult:
    id: str
    name: str
    type: str
    balance: float
    institution: str
    userId: str
    createdAt: datetime
    updatedAt: datetime
