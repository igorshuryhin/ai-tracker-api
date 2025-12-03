from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from ai_tracker_api.account.schemas import BankAccount, AccountType
from ai_tracker_api.user.schemas import User
from ai_tracker_api.shared.fake import generic
import random


def generate_account(user_id: str):
    account_types = list(AccountType)
    return BankAccount(
        name=generic.finance.company(),
        type=random.choice(account_types),
        balance=round(random.uniform(-10000, 100000), 2),
        institution=generic.finance.company(),
        userId=user_id,
    )


async def seed_accounts(session: AsyncSession) -> list[BankAccount]:
    result = await session.execute(select(User))
    users = result.scalars().all()

    if not users:
        raise ValueError("No users found. Please seed users first.")

    accounts: list[BankAccount] = []

    for user in users:
        num_accounts = random.randint(2, 4)
        for _ in range(num_accounts):
            account = generate_account(user.id)
            accounts.append(account)

    session.add_all(accounts)

    await session.flush()

    return accounts
