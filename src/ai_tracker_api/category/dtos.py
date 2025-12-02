from pydantic import BaseModel
from datetime import datetime


class CategoryDto(BaseModel):
    id: str
    name: str
    description: str | None = None
    userId: str | None = None
    createdAt: datetime
    updatedAt: datetime
