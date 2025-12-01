from dataclasses import dataclass
from datetime import datetime


@dataclass
class CreateAccountData:
    name: str
    accountType: str
    balance: float
    institution: str
    userId: str


@dataclass
class UpdateAccountData:
    name: str | None = None
    accountType: str | None = None
    balance: float | None = None
    institution: str | None = None


@dataclass
class AccountResult:
    id: str
    name: str
    accountType: str
    balance: float
    institution: str
    userId: str
    createdAt: datetime
    updatedAt: datetime
