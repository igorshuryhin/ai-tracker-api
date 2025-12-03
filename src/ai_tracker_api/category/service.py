from sqlalchemy import select
from ai_tracker_api.category.models import CategoryResult, CreateCategoryData
from ai_tracker_api.database.session import async_session
from ai_tracker_api.category.mappers import to_category_result
from ai_tracker_api.category.schemas import Category
from ai_tracker_api.user.schemas import User
from ai_tracker_api.user.exceptions import UserNotFoundException
from ai_tracker_api.shared.shared_exceptions import AccessForbiddenException
from ai_tracker_api.category.exceptions import CategoryNotFoundException
from typing import List


async def get_categories_by_user_id(user_id: str) -> List[CategoryResult]:
    async with async_session() as session:
        user = await session.get(User, user_id)

        if not user:
            raise UserNotFoundException()

        result = await session.execute(
            select(Category).where(Category.userId == user_id)
        )

        categories = result.scalars().all()
        return [to_category_result(category) for category in categories]


async def create_category(data: CreateCategoryData) -> CategoryResult:
    async with async_session() as session:
        user = await session.get(User, data.userId)

        if not user:
            raise UserNotFoundException()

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
            raise CategoryNotFoundException()

        if category.userId != user_id:
            raise AccessForbiddenException()

        await session.delete(category)
        await session.commit()
