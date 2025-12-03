from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from ai_tracker_api.category.schemas import Category
from ai_tracker_api.user.schemas import User
from ai_tracker_api.shared.fake import generic
import random


async def seed_categories(session: AsyncSession) -> list[Category]:
    result = await session.execute(select(User))
    users = result.scalars().all()

    if not users:
        raise ValueError("No users found. Please seed users first.")

    categories: list[Category] = []

    existing_categories_result = await session.execute(select(Category))
    existing_categories = existing_categories_result.scalars().all()
    existing_category_keys = {(cat.userId, cat.name) for cat in existing_categories}

    global_category_names = [
        "Uncategorized",
        "Transfer",
        "Refund",
    ]
    for name in global_category_names:
        if (None, name) not in existing_category_keys:
            category = Category(
                name=name,
                description=generic.text.text(),
                userId=None,
            )
            categories.append(category)

    category_names = [
        "Food & Dining",
        "Shopping",
        "Transportation",
        "Bills & Utilities",
        "Entertainment",
        "Healthcare",
        "Travel",
        "Education",
        "Personal Care",
        "Gifts & Donations",
        "Income",
        "Investments",
        "Other",
    ]

    for user in users:
        num_categories = random.randint(5, 8)
        available_names = category_names.copy()
        random.shuffle(available_names)
        selected_names = available_names[:num_categories]

        for name in selected_names:
            if (user.id, name) not in existing_category_keys:
                category = Category(
                    name=name,
                    description=generic.text.text(),
                    userId=user.id,
                )
                categories.append(category)

    if categories:
        session.add_all(categories)
        await session.flush()

    return categories
