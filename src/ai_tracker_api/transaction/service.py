from sqlalchemy import select, or_, func
from sqlalchemy.orm import selectinload
from ai_tracker_api.transaction.models import (
    DeleteTransactionsData,
    TransactionResult,
    CreaeteBulkTransactionData,
    FilterTransaction,
)
from ai_tracker_api.user.exceptions import UserNotFoundException
from ai_tracker_api.account.exceptions import AccountNotFoundException
from ai_tracker_api.category.exceptions import CategoryNotFoundException
from ai_tracker_api.transaction.exceptions import TransactionNotFoundException
from ai_tracker_api.shared.shared_exceptions import AccessForbiddenException
from ai_tracker_api.transaction.mappers import to_transaction_result
from ai_tracker_api.database.session import async_session
from ai_tracker_api.transaction.schemas import Transaction
from ai_tracker_api.user.schemas import User
from ai_tracker_api.account.schemas import BankAccount
from ai_tracker_api.category.schemas import Category
from ai_tracker_api.shared.pagination import PaginationResult
from typing import List


async def create_bulk_transactions(
    data: CreaeteBulkTransactionData,
) -> List[TransactionResult]:
    async with async_session() as session:
        user = session.get(User, data.transactions[0].userId)
        if not user:
            raise UserNotFoundException()

        transactions = []
        for transaction_data in data.transactions:
            transaction = Transaction(
                date=transaction_data.date,
                amount=transaction_data.amount,
                description=transaction_data.description,
                descriptionPrettified=transaction_data.descriptionPrettified,
                merchant=transaction_data.merchant,
                userId=transaction_data.userId,
            )

            account = await session.get(BankAccount, transaction_data.accountId)

            if not account:
                raise AccountNotFoundException()

            transaction.account = account
            transaction.accountId = account.id

            if transaction_data.categoryId:
                category = await session.get(Category, transaction_data.categoryId)

                if not category:
                    raise CategoryNotFoundException()
                transaction.category = category
                transaction.categoryId = category.id

            session.add(transaction)
            transactions.append(transaction)

        await session.commit()

        for transaction in transactions:
            await session.refresh(transaction, ["account", "category"])

        return [to_transaction_result(transaction) for transaction in transactions]


async def delete_transactions(data: DeleteTransactionsData) -> None:
    async with async_session() as session:
        user = session.get(User, data.userId)

        if not user:
            raise UserNotFoundException()

        for transaction_id in data.transactionIds:
            transaction = await session.get(Transaction, transaction_id)

            if not transaction:
                raise TransactionNotFoundException()

            if transaction.userId != data.userId:
                raise AccessForbiddenException()

            await session.delete(transaction)
            await session.commit()


async def get_transactions(
    data: FilterTransaction,
    page: int = 1,
    page_size: int = 20,
) -> PaginationResult[TransactionResult]:
    async with async_session() as session:
        user = await session.get(User, data.userId)

        if not user:
            raise UserNotFoundException()

        base_conditions = [Transaction.userId == data.userId]

        if data.categoryIds:
            base_conditions.append(Transaction.categoryId.in_(data.categoryIds))

        if data.accountIds:
            base_conditions.append(Transaction.accountId.in_(data.accountIds))

        if data.dateFrom:
            base_conditions.append(Transaction.date >= data.dateFrom)

        if data.dateTo:
            base_conditions.append(Transaction.date <= data.dateTo)

        if data.search:
            pattern = f"%{data.search}%"
            base_conditions.append(
                or_(
                    Transaction.description.ilike(pattern),
                    Transaction.descriptionPrettified.ilike(pattern),
                    Transaction.merchant.ilike(pattern),
                )
            )

        base_query = select(Transaction).where(*base_conditions)

        count_query = select(func.count(Transaction.id)).where(*base_conditions)
        total_result = await session.execute(count_query)
        total = total_result.scalar_one()

        offset = (page - 1) * page_size
        pages = (total + page_size - 1) // page_size if total > 0 else 0

        query = (
            base_query.options(
                selectinload(Transaction.account),
                selectinload(Transaction.category),
            )
            .order_by(Transaction.date.desc())
            .offset(offset)
            .limit(page_size)
        )

        result = await session.execute(query)
        transactions = result.scalars().all()

        return PaginationResult[TransactionResult](
            items=[to_transaction_result(transaction) for transaction in transactions],
            page=page,
            page_size=page_size,
            total=total,
            pages=pages,
        )
