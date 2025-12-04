from dataclasses import asdict
from ai_tracker_api.category.models import CategoryResult
from ai_tracker_api.category.schemas import Category
from ai_tracker_api.category.dtos import CategoryDto, CategoryPaginatedResponse
from ai_tracker_api.shared.pagination import PaginationResult


def to_category_result(category: Category) -> CategoryResult:
    return CategoryResult(
        id=category.id,
        name=category.name,
        description=category.description,
        userId=category.userId,
        createdAt=category.createdAt,
        updatedAt=category.updatedAt,
    )


def to_category_paginated_response(
    result: PaginationResult[CategoryResult],
) -> CategoryPaginatedResponse:
    return CategoryPaginatedResponse(
        items=[CategoryDto(**asdict(category)) for category in result.items],
        page=result.page,
        page_size=result.page_size,
        total=result.total,
        pages=result.pages,
    )
