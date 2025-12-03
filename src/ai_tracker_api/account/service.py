from sqlalchemy import select
from ai_tracker_api.account.models import AccountResult, CreateAccountData
from ai_tracker_api.account.mappers import to_account_result
from ai_tracker_api.account.schemas import BankAccount
from ai_tracker_api.user.schemas import User
from ai_tracker_api.database.session import async_session
from ai_tracker_api.user.exceptions import UserNotFoundException
from ai_tracker_api.account.exceptions import AccountNotFoundException
from ai_tracker_api.shared.shared_exceptions import AccessForbiddenException
from typing import List


async def get_bank_accounts_by_user_id(user_id: str) -> List[AccountResult]:
    async with async_session() as session:
        user = session.get(User, user_id)

        if not user:
            raise UserNotFoundException()

        result = await session.execute(
            select(BankAccount).where(BankAccount.userId == user_id)
        )

        accounts = result.scalars().all()
        return [to_account_result(account) for account in accounts]


async def create_bank_account(data: CreateAccountData) -> AccountResult:
    async with async_session() as session:
        user = await session.get(User, data.userId)

        if user is None:
            raise UserNotFoundException()

        account = BankAccount(
            name=data.name,
            type=data.type,
            institution=data.institution,
            balance=data.balance,
            userId=data.userId,
        )

        session.add(account)
        await session.commit()
        await session.refresh(account)
        return to_account_result(account)


async def delete_bank_account(account_id: str, user_id: str) -> None:
    async with async_session() as session:
        account = await session.get(BankAccount, account_id)
        user = await session.get(User, user_id)

        if not user:
            raise UserNotFoundException()

        if not account:
            raise AccountNotFoundException()

        if account.userId != user_id:
            raise AccessForbiddenException()

        await session.delete(account)
        await session.commit()
