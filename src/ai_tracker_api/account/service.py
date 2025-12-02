from sqlalchemy import select
from ai_tracker_api.account.models import AccountResult, CreateAccountData
from ai_tracker_api.account.mappers import to_account_result
from ai_tracker_api.account.schemas import BankAccount
from ai_tracker_api.user.schemas import User
from ai_tracker_api.database.session import async_session
from typing import List
from fastapi import HTTPException


async def get_bank_accounts_by_user_id(user_id: str) -> List[AccountResult]:
    async with async_session() as session:
        result = await session.execute(
            select(BankAccount).where(BankAccount.userId == user_id)
        )

        accounts = result.scalars().all()
        return [to_account_result(account) for account in accounts]


async def create_bank_account(data: CreateAccountData) -> AccountResult:
    async with async_session() as session:
        user = await session.get(User, data.userId)

        if user is None:
            raise HTTPException(
                status_code=404, detail=f"User with id '{data.userId}' not found"
            )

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

        if not account:
            raise HTTPException(
                status_code=404, detail=f"Bank account with id '{account_id}' not found"
            )

        if account.userId != user_id:
            raise HTTPException(
                status_code=403,
                detail="You do not have permission to delete this bank account",
            )

        await session.delete(account)
        await session.commit()
