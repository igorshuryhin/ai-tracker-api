from dataclasses import dataclass
from datetime import datetime


@dataclass
class CreateCategoryData:
    name: str
    description: str
    userId: str


@dataclass
class CategoryResult:
    id: str
    name: str
    description: str
    userId: str | None
    createdAt: datetime
    updatedAt: datetime
