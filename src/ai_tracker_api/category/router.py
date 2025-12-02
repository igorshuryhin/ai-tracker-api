from dataclasses import asdict
from typing import Annotated, List
from fastapi import APIRouter, Query
from ai_tracker_api.category.dtos import CategoryDto
from ai_tracker_api.category.models import CreateCategoryData
from ai_tracker_api.category import service as category_service


router = APIRouter()


@router.get(
    "/categories",
    tags=["categories"],
)
async def get_categories(
    userId: Annotated[
        str, Query(description="The ID of the user to get categories for")
    ],
) -> List[CategoryDto]:
    result = await category_service.get_categories_by_user_id(userId)
    return [CategoryDto(**asdict(category)) for category in result]


@router.post(
    "/categories",
    tags=["categories"],
)
async def create_category(data: CreateCategoryData) -> CategoryDto:
    result = await category_service.create_category(data)
    return CategoryDto(**asdict(result))


@router.delete(
    "/categories/{id}",
    tags=["categories"],
)
async def delete_category(
    id: str,
    userId: Annotated[
        str, Query(description="The ID of the user who owns the category")
    ],
) -> dict:
    await category_service.delete_category(id, userId)
    return {"message": "Category deleted successfully"}
