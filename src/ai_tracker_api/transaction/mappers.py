from dataclasses import asdict
from ai_tracker_api.transaction.models import (
    TransactionResult,
    TransactionCategoryResult,
    TransactionAccountResult,
    AnalyzeTransactionData,
)
from ai_tracker_api.transaction.schemas import Transaction
from ai_tracker_api.transaction.dtos import TransactionDto, TransactionPaginatedResponse
from ai_tracker_api.account.schemas import BankAccount
from ai_tracker_api.category.schemas import Category
from ai_tracker_api.shared.pagination import PaginationResult
from typing import Any
from ai_tracker_api.transaction.models import AnalyzedTransaction


def to_transaction_result(transaction: Transaction) -> TransactionResult:
    return TransactionResult(
        id=transaction.id,
        date=transaction.date,
        amount=transaction.amount,
        description=transaction.description,
        descriptionPrettified=transaction.descriptionPrettified,
        merchant=transaction.merchant,
        userId=transaction.userId,
        createdAt=transaction.createdAt,
        updatedAt=transaction.updatedAt,
        account=to_transaction_account_result(transaction.account),
        category=to_transaction_category_result(transaction.category),
    )


def to_transaction_account_result(account: BankAccount) -> TransactionAccountResult:
    return TransactionAccountResult(
        id=account.id,
        name=account.name,
        type=account.type,
    )


def to_transaction_category_result(
    category: Category | None,
) -> TransactionCategoryResult | None:
    if not category:
        return None

    return TransactionCategoryResult(
        id=category.id,
        name=category.name,
    )


def to_transaction_paginated_response(
    result: PaginationResult[TransactionResult],
) -> TransactionPaginatedResponse:
    return TransactionPaginatedResponse(
        items=[TransactionDto(**asdict(transaction)) for transaction in result.items],
        page=result.page,
        page_size=result.page_size,
        total=result.total,
        pages=result.pages,
    )


def to_analyzed_transaction(
    analysis: dict[str, Any], transaction_data: AnalyzeTransactionData
) -> AnalyzedTransaction:
    return AnalyzedTransaction(
        date=transaction_data.date,
        amount=transaction_data.amount,
        description=transaction_data.description or "",
        descriptionPrettified=analysis["descriptionPrettified"],
        merchant=analysis["merchant"],
        categoryId=analysis["categoryId"],
        category=analysis["category"],
        isUncertain=analysis["isUncertain"],
        accountId=transaction_data.accountId,
        userId=transaction_data.userId,
    )
