from pydantic import BaseModel
from datetime import datetime


class AccountDto(BaseModel):
    id: str
    name: str
    type: str
    balance: float
    institution: str
    userId: str
    createdAt: datetime
    updatedAt: datetime
