import json
from loguru import logger
from sqlalchemy import select, or_, func
from sqlalchemy.orm import selectinload
from ai_tracker_api.transaction.models import (
    DeleteTransactionsData,
    TransactionResult,
    CreaeteBulkTransactionData,
    FilterTransaction,
    AnalyzeTransactions,
    AnalyzeTransactionData,
    AnalyzedTransaction,
)
from ai_tracker_api.category.enums import CategoryType
from ai_tracker_api.user.exceptions import UserNotFoundException
from ai_tracker_api.account.exceptions import AccountNotFoundException
from ai_tracker_api.category.exceptions import CategoryNotFoundException
from ai_tracker_api.transaction.exceptions import TransactionNotFoundException
from ai_tracker_api.shared.shared_exceptions import (
    AccessForbiddenException,
    OpenAIException,
)
from ai_tracker_api.transaction.mappers import (
    to_transaction_result,
    to_analyzed_transaction,
)
from ai_tracker_api.database.session import async_session
from ai_tracker_api.transaction.schemas import Transaction
from ai_tracker_api.user.schemas import User
from ai_tracker_api.account.schemas import BankAccount, AccountType
from ai_tracker_api.category.schemas import Category
from ai_tracker_api.shared.pagination import PaginationResult
from typing import List, Any
from openai import AsyncOpenAI
from ai_tracker_api.config.settings import settings


openai_client = AsyncOpenAI(
    api_key=settings.openai_api_key,
)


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


async def analyze_transaction_with_openai(
    transaction_data: AnalyzeTransactionData,
    is_credit_card: str,
) -> dict[str, Any]:
    categories_str = ", ".join(
        [f"{cat['name']} ({cat['description']})" for cat in CategoryType]
    )
    prompt = f"""
                Analyze the following financial transaction and extract:
                1. Category: Pick one of the following categories: {categories_str}
                2. Description: Prettify the description of the transaction very short and concise, make it easier to read and understand. Follow this pattern: "Merchant Name - Service type/name (if known), City (if known)"
                3. Merchant: The merchant name if you can identify it, empty string if not known.
                4. Expense Type: 'expense' or 'income' based on the amount (note: refunds are considered income)
                5. If you are unsertain about the category, flag it in the response. 'isUncertain': true

                {is_credit_card}

                Remember that some of the transactions may be credit card payments, 
                Transaction details:
                - Merchant: {transaction_data.merchant}
                - Description: {transaction_data.description}

                Respond with ONLY a valid JSON object in this exact format (no markdown, no extra text):
                {{
                "category": "category name here, you must pick only existing categories from the list above",
                "descriptionPrettified": "prettified description of the transaction",
                "merchant": "merchant name if known, empty string if not known",
                "expenseType": "expense or income based on the amount",
                "isUncertain": "true if you are uncertain about the category, false otherwise"
                }}
            """

    response = await openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a financial transaction analyzer. Always respond with valid JSON only, no markdown formatting.",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.3,
        max_tokens=500,
        response_format={"type": "json_object"},
    )

    content = response.choices[0].message.content

    if not content:
        raise OpenAIException()

    try:
        parsed_content = json.loads(content)

        logger.info(f"Transaction Analysis PROMPT: {prompt}")
        logger.info(f"Transaction Analysis RESPONSE: {content}")
        logger.info(f"Transaction Analysis RESULT: {parsed_content}")

        return parsed_content
    except Exception as e:
        logger.error(f"Error analyzing transaction: {e}")
        return {
            "category": "Other",
            "descriptionPrettified": "-",
            "merchant": "-",
            "expenseType": "expense",
            "isUncertain": True,
        }


async def analyze_transactions(data: AnalyzeTransactions) -> List[AnalyzedTransaction]:
    async with async_session() as session:
        user = await session.get(User, data.userId)
        account = await session.get(BankAccount, data.accountId)
        is_credit_card = ""

        if not user:
            raise UserNotFoundException()

        if not account:
            raise AccountNotFoundException()

        if account.type == AccountType.CREDIT_CARD:
            is_credit_card = "Note: This is a credit card transaction, so if the transaction is a credit card payment, it should be categorized as 'Transfer'"

        analyzed_transactions = []
        for tx_data in data.transactions:
            if tx_data.userId != user.id:
                raise AccessForbiddenException()

            analysis = await analyze_transaction_with_openai(
                transaction_data=tx_data,
                is_credit_card=is_credit_card,
            )

            category_id = (
                (
                    await session.execute(
                        select(Category.id).where(Category.name == analysis["category"])
                    )
                )
                .scalars()
                .first()
            )

            if not category_id:
                category = Category(
                    name=analysis["category"],
                    description=analysis["category"],
                    userId=user.id,
                )
                session.add(category)
                await session.commit()
                category_id = category.id

            analysis["categoryId"] = category_id

            analyzed_transactions.append(to_analyzed_transaction(analysis, tx_data))

        return analyzed_transactions
