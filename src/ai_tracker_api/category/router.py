from dataclasses import asdict
from typing import Annotated
from fastapi import APIRouter, Query, status
from ai_tracker_api.category.dtos import (
    CategoryDto,
    CategoryNotFoundExceptionDto,
    CategoryPaginatedResponse,
)
from ai_tracker_api.category.models import CreateCategoryData
from ai_tracker_api.category.exceptions import (
    CategoryNotFoundException,
    APICategoryNotFoundException,
)
from ai_tracker_api.category.mappers import to_category_paginated_response
from ai_tracker_api.user.exceptions import (
    UserNotFoundException,
    APIUserNotFoundException,
)
from ai_tracker_api.user.dtos import UserNotFoundExceptionDto
from ai_tracker_api.shared.dtos import AccessForbiddenExceptionDto
from ai_tracker_api.shared.shared_exceptions import (
    AccessForbiddenException,
    APIAccessForbiddenException,
)
from ai_tracker_api.category import service as category_service


router = APIRouter()


@router.get(
    "/categories",
    tags=["categories"],
    responses={
        status.HTTP_404_NOT_FOUND: {"model": UserNotFoundExceptionDto},
    },
)
async def get_categories(
    userId: Annotated[
        str, Query(description="The ID of the user to get categories for")
    ],
    page: Annotated[int, Query(ge=1, description="Page number")] = 1,
    page_size: Annotated[
        int, Query(ge=1, le=100, description="Number of items per page")
    ] = 20,
) -> CategoryPaginatedResponse:
    try:
        result = await category_service.get_categories_by_user_id(
            userId, page, page_size
        )
    except UserNotFoundException:
        raise APIUserNotFoundException()

    return to_category_paginated_response(result)


@router.post(
    "/categories",
    tags=["categories"],
    responses={
        status.HTTP_404_NOT_FOUND: {"model": UserNotFoundExceptionDto},
    },
)
async def create_category(data: CreateCategoryData) -> CategoryDto:
    try:
        result = await category_service.create_category(data)
    except UserNotFoundException:
        raise APIUserNotFoundException()

    return CategoryDto(**asdict(result))


@router.delete(
    "/categories/{id}",
    tags=["categories"],
    responses={
        status.HTTP_404_NOT_FOUND: {"model": CategoryNotFoundExceptionDto},
        status.HTTP_403_FORBIDDEN: {"model": AccessForbiddenExceptionDto},
    },
)
async def delete_category(
    id: str,
    userId: Annotated[
        str, Query(description="The ID of the user who owns the category")
    ],
) -> dict:
    try:
        await category_service.delete_category(id, userId)
    except CategoryNotFoundException:
        raise APICategoryNotFoundException()
    except AccessForbiddenException:
        raise APIAccessForbiddenException()

    return {"message": "Category deleted successfully"}
