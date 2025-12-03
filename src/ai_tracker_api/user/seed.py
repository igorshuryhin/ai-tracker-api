from sqlalchemy.ext.asyncio import AsyncSession
from ai_tracker_api.user.schemas import User
from ai_tracker_api.shared.fake import generic


def generate_user():
    return User(
        email=generic.person.email(),
        firstName=generic.person.first_name(),
        lastName=generic.person.last_name(),
    )


async def seed_users(session: AsyncSession) -> list[User]:
    users: list[User] = []

    for _ in range(0, 10):
        user = generate_user()
        users.append(user)

    session.add_all(users)

    await session.flush()

    return users
