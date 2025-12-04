from typing import Literal
from pydantic import BaseModel
from datetime import datetime

from ai_tracker_api.category.enums import CategoryExceptionCode
from ai_tracker_api.shared.exceptions import ExceptionDto
from ai_tracker_api.shared.pagination import PaginatedResponse


class CategoryDto(BaseModel):
    id: str
    name: str
    description: str | None = None
    userId: str | None = None
    createdAt: datetime
    updatedAt: datetime


class CategoryNotFoundExceptionDto(
    ExceptionDto[Literal[CategoryExceptionCode.CATEGORY_NOT_FOUND]]
):
    pass


class CategoryAlreadyExistsExceptionDto(
    ExceptionDto[Literal[CategoryExceptionCode.CATEGORY_NOT_FOUND]]
):
    pass


class CategoryPaginatedResponse(PaginatedResponse[CategoryDto]):
    pass
