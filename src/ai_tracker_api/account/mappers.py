from ai_tracker_api.account.models import AccountResult
from ai_tracker_api.account.schemas import BankAccount


def to_account_result(account: BankAccount) -> AccountResult:
    return AccountResult(
        id=account.id,
        name=account.name,
        type=account.type,
        balance=account.balance,
        institution=account.institution,
        userId=account.userId,
        createdAt=account.createdAt,
        updatedAt=account.updatedAt,
    )
