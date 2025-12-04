from dataclasses import asdict
from fastapi import APIRouter, Query, status
from ai_tracker_api.account.dtos import (
    AccountDto,
    AccountNotFoundExceptionDto,
    AccountPaginatedResponse,
)
from ai_tracker_api.account.models import CreateAccountData
from ai_tracker_api.account.exceptions import (
    AccountNotFoundException,
    APIAccountNotFoundException,
)
from ai_tracker_api.account.mappers import to_account_paginated_response
from ai_tracker_api.user.exceptions import (
    UserNotFoundException,
    APIUserNotFoundException,
)
from ai_tracker_api.user.dtos import UserNotFoundExceptionDto
from ai_tracker_api.shared.dtos import AccessForbiddenExceptionDto
from ai_tracker_api.shared.shared_exceptions import (
    AccessForbiddenException,
    APIAccessForbiddenException,
)
from ai_tracker_api.account import service as account_service
from typing import Annotated, Union


router = APIRouter()


@router.get(
    "/bank-accounts",
    tags=["bank-accounts"],
    responses={
        status.HTTP_404_NOT_FOUND: {"model": UserNotFoundExceptionDto},
    },
)
async def get_bank_accounts(
    user_id: Annotated[
        str, Query(description="The ID of the user to get bank account for")
    ],
    page: Annotated[int, Query(ge=1, description="Page number")] = 1,
    page_size: Annotated[
        int, Query(ge=1, le=100, description="Number of items per page")
    ] = 20,
) -> AccountPaginatedResponse:
    try:
        result = await account_service.get_bank_accounts_by_user_id(
            user_id, page, page_size
        )
    except UserNotFoundException:
        raise APIUserNotFoundException()

    return to_account_paginated_response(result)


@router.post(
    "/bank-accounts",
    tags=["bank-accounts"],
    responses={
        status.HTTP_404_NOT_FOUND: {"model": UserNotFoundExceptionDto},
    },
)
async def create_bank_account(data: CreateAccountData) -> AccountDto:
    try:
        result = await account_service.create_bank_account(data)
    except UserNotFoundException:
        raise APIUserNotFoundException()

    return AccountDto(**asdict(result))


@router.delete(
    "/bank-accounts/{id}",
    tags=["bank-accounts"],
    responses={
        status.HTTP_404_NOT_FOUND: {
            "model": Union[UserNotFoundExceptionDto, AccountNotFoundExceptionDto]
        },
        status.HTTP_403_FORBIDDEN: {"model": AccessForbiddenExceptionDto},
    },
)
async def delete_bank_account(
    id: str,
    userId: Annotated[
        str, Query(description="The ID of the user who owns the bank account")
    ],
) -> dict:
    try:
        await account_service.delete_bank_account(id, userId)
    except UserNotFoundException:
        raise APIUserNotFoundException()
    except AccountNotFoundException:
        raise APIAccountNotFoundException()
    except AccessForbiddenException:
        raise APIAccessForbiddenException()

    return {"message": "Bank account deleted successfully"}
