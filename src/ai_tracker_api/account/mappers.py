from dataclasses import asdict
from ai_tracker_api.account.models import AccountResult
from ai_tracker_api.account.schemas import BankAccount
from ai_tracker_api.account.dtos import AccountDto, AccountPaginatedResponse
from ai_tracker_api.shared.pagination import PaginationResult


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


def to_account_paginated_response(
    result: PaginationResult[AccountResult],
) -> AccountPaginatedResponse:
    return AccountPaginatedResponse(
        items=[AccountDto(**asdict(account)) for account in result.items],
        page=result.page,
        page_size=result.page_size,
        total=result.total,
        pages=result.pages,
    )
