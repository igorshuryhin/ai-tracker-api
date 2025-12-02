from pydantic import BaseModel
from datetime import datetime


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
