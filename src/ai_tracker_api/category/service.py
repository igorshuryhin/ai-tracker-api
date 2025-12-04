from sqlalchemy import select, func
from ai_tracker_api.category.models import CategoryResult, CreateCategoryData
from ai_tracker_api.database.session import async_session
from ai_tracker_api.category.mappers import to_category_result
from ai_tracker_api.category.schemas import Category
from ai_tracker_api.user.schemas import User
from ai_tracker_api.user.exceptions import UserNotFoundException
from ai_tracker_api.shared.shared_exceptions import AccessForbiddenException
from ai_tracker_api.category.exceptions import CategoryNotFoundException
from ai_tracker_api.shared.pagination import PaginationResult


async def get_categories_by_user_id(
    user_id: str,
    page: int = 1,
    page_size: int = 20,
) -> PaginationResult[CategoryResult]:
    async with async_session() as session:
        user = await session.get(User, user_id)

        if not user:
            raise UserNotFoundException()

        base_conditions = [Category.userId == user_id]

        base_query = select(Category).where(*base_conditions)

        count_query = select(func.count(Category.id)).where(*base_conditions)
        total_result = await session.execute(count_query)
        total = total_result.scalar_one()

        offset = (page - 1) * page_size
        pages = (total + page_size - 1) // page_size if total > 0 else 0

        query = (
            base_query.order_by(Category.createdAt.desc())
            .offset(offset)
            .limit(page_size)
        )

        result = await session.execute(query)
        categories = result.scalars().all()

        return PaginationResult[CategoryResult](
            items=[to_category_result(category) for category in categories],
            page=page,
            page_size=page_size,
            total=total,
            pages=pages,
        )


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
