from dataclasses import asdict
from fastapi import APIRouter, Query
from ai_tracker_api.account.dtos import AccountDto
from ai_tracker_api.account.models import CreateAccountData
from ai_tracker_api.account import service as account_service
from typing import Annotated, List


router = APIRouter()


@router.get(
    "/bank-accounts",
    tags=["bank-accounts"],
)
async def get_bank_accounts(
    user_id: Annotated[
        str, Query(description="The ID of the user to get bank account for")
    ],
) -> List[AccountDto]:
    result = await account_service.get_bank_accounts_by_user_id(user_id)

    return [AccountDto(**asdict(account)) for account in result]


@router.post(
    "/bank-accounts",
    tags=["bank-accounts"],
)
async def create_bank_account(data: CreateAccountData) -> AccountDto:
    result = await account_service.create_bank_account(data)
    return AccountDto(**asdict(result))


@router.delete(
    "/bank-accounts/{id}",
    tags=["bank-accounts"],
)
async def delete_bank_account(
    id: str,
    userId: Annotated[
        str, Query(description="The ID of the user who owns the bank account")
    ],
) -> dict:
    await account_service.delete_bank_account(id, userId)

    return {"message": "Bank account deleted successfully"}
