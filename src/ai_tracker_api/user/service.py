from sqlalchemy import select
from sqlalchemy.orm import selectinload
from ai_tracker_api.user.models import UserResult, CreateUserData, FullUserResult
from ai_tracker_api.user.mappers import to_full_user_result, to_user_result
from ai_tracker_api.user.schemas import User
from ai_tracker_api.user.exceptions import (
    UserAlreadyExistsException,
    UserNotFoundException,
)
from ai_tracker_api.database.session import async_session


async def create_user(data: CreateUserData) -> UserResult:
    async with async_session() as session:
        user = await get_user_by_email(data.email)

        if user:
            raise UserAlreadyExistsException()

        user = User(
            firstName=data.firstName,
            lastName=data.lastName,
            email=data.email,
        )
        session.add(user)
        await session.commit()
        await session.refresh(user)
        return to_user_result(user)


async def get_user_by_id(user_id: str) -> FullUserResult:
    async with async_session() as session:
        result = await session.execute(
            select(User)
            .where(User.id == user_id)
            .options(
                selectinload(User.accounts),
                selectinload(User.categories),
                selectinload(User.transactions),
            )
        )

        user = result.scalar_one_or_none()

        if not user:
            raise UserNotFoundException()

        return to_full_user_result(user)


async def get_user_by_email(email: str) -> UserResult:
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.email == email))

        if not user:
            raise UserNotFoundException()

        return to_user_result(user)


async def get_all_users() -> list[UserResult]:
    async with async_session() as session:
        result = await session.execute(select(User))
        users = result.scalars().all()
        return [to_user_result(user) for user in users]
