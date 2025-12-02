from sqlalchemy import select
from ai_tracker_api.category.models import CategoryResult, CreateCategoryData
from ai_tracker_api.database.session import async_session
from ai_tracker_api.category.mappers import to_category_result
from ai_tracker_api.category.schemas import Category
from ai_tracker_api.user.schemas import User
from typing import List
from fastapi import HTTPException


async def get_categories_by_user_id(user_id: str) -> List[CategoryResult]:
    async with async_session() as session:
        user = await session.get(User, user_id)

        if not user:
            raise HTTPException(
                status_code=404, detail=f"User with id '{user_id}' not found"
            )

        result = await session.execute(
            select(Category).where(Category.userId == user_id)
        )

        categories = result.scalars().all()
        return [to_category_result(category) for category in categories]


async def create_category(data: CreateCategoryData) -> CategoryResult:
    async with async_session() as session:
        user = await session.get(User, data.userId)

        if not user:
            raise HTTPException(
                status_code=404, detail=f"User with id '{data.userId}' not found"
            )

        category = Category(
            name=data.name,
            description=data.description,
            userId=data.userId,
        )

        session.add(category)
        await session.commit()
        await session.refresh(category)
        return to_category_result(category)


async def delete_category(category_id: str, user_id: str) -> None:
    async with async_session() as session:
        category = await session.get(Category, category_id)

        if not category:
            raise HTTPException(
                status_code=404, detail=f"Category with id '{category_id}' not found"
            )

        if category.userId != user_id:
            raise HTTPException(
                status_code=403,
                detail="You do not have permission to delete this category",
            )

        await session.delete(category)
        await session.commit()
