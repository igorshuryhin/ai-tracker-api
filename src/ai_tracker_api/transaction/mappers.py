from ai_tracker_api.transaction.models import (
    TransactionResult,
    TransactionCategoryResult,
    TransactionAccountResult,
)
from ai_tracker_api.transaction.schemas import Transaction
from ai_tracker_api.account.schemas import BankAccount
from ai_tracker_api.category.schemas import Category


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
