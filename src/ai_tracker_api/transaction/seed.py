from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from ai_tracker_api.transaction.schemas import Transaction
from ai_tracker_api.account.schemas import BankAccount
from ai_tracker_api.category.schemas import Category
from ai_tracker_api.shared.fake import generic
from datetime import datetime, timedelta
import random


def generate_transaction(account_id: str, user_id: str, category_id: str | None = None):
    days_ago = random.randint(0, 90)
    date = datetime.now() - timedelta(days=days_ago)

    amount = round(random.uniform(-5000, 10000), 2)

    merchant_names = [
        "Amazon",
        "Walmart",
        "Target",
        "Starbucks",
        "McDonald's",
        "Shell",
        "Exxon",
        "CVS Pharmacy",
        "Walgreens",
        "Home Depot",
        "Best Buy",
        "Costco",
        "Whole Foods",
        "Trader Joe's",
        "Uber",
        "Lyft",
        "Netflix",
        "Spotify",
        "Apple Store",
        "Google Play",
    ]

    merchant = random.choice(merchant_names) if random.random() > 0.3 else None

    descriptions = [
        f"Purchase at {merchant or 'Store'}",
        f"Payment to {merchant or 'Merchant'}",
        f"Transaction #{random.randint(1000, 9999)}",
        generic.text.text(),
    ]

    description = random.choice(descriptions)
    description_prettified = merchant if merchant else None

    return Transaction(
        date=date,
        amount=amount,
        description=description,
        descriptionPrettified=description_prettified,
        merchant=merchant,
        accountId=account_id,
        categoryId=category_id,
        userId=user_id,
    )


async def seed_transactions(session: AsyncSession) -> list[Transaction]:
    accounts_result = await session.execute(select(BankAccount))
    accounts = accounts_result.scalars().all()

    if not accounts:
        raise ValueError("No accounts found. Please seed accounts first.")

    categories_result = await session.execute(select(Category))
    categories = categories_result.scalars().all()

    transactions: list[Transaction] = []

    for account in accounts:
        num_transactions = random.randint(10, 30)
        for _ in range(num_transactions):
            category = (
                random.choice(categories)
                if categories and random.random() > 0.2
                else None
            )
            transaction = generate_transaction(
                account_id=account.id,
                user_id=account.userId,
                category_id=category.id if category else None,
            )
            transactions.append(transaction)

    session.add_all(transactions)

    await session.flush()

    return transactions
