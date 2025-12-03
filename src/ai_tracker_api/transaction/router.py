from dataclasses import asdict
from fastapi import APIRouter, status
from ai_tracker_api.transaction.dtos import (
    TransactionDto,
    TransactionNotFoundExceptionDto,
)
from ai_tracker_api.transaction.models import (
    CreaeteBulkTransactionData,
    DeleteTransactionsData,
    FilterTransaction,
)
from ai_tracker_api.transaction.exceptions import (
    TransactionNotFoundException,
    APITransactionNotFoundException,
)
from ai_tracker_api.user.exceptions import (
    UserNotFoundException,
    APIUserNotFoundException,
)
from ai_tracker_api.account.exceptions import (
    AccountNotFoundException,
    APIAccountNotFoundException,
)
from ai_tracker_api.category.exceptions import (
    CategoryNotFoundException,
    APICategoryNotFoundException,
)
from ai_tracker_api.user.dtos import UserNotFoundExceptionDto
from ai_tracker_api.category.dtos import CategoryNotFoundExceptionDto
from ai_tracker_api.account.dtos import AccountNotFoundExceptionDto
from ai_tracker_api.shared.dtos import AccessForbiddenExceptionDto
from ai_tracker_api.shared.shared_exceptions import (
    AccessForbiddenException,
    APIAccessForbiddenException,
)
from ai_tracker_api.transaction import service as transaction_service
from typing import List, Union


router = APIRouter()


@router.get(
    "/transactions",
    tags=["transactions"],
    responses={
        status.HTTP_404_NOT_FOUND: {"model": UserNotFoundExceptionDto},
    },
)
async def get_transactions(data: FilterTransaction) -> List[TransactionDto]:
    try:
        result = await transaction_service.get_transactions(data)
    except UserNotFoundException:
        raise APIUserNotFoundException()

    return [TransactionDto(**asdict(transaction)) for transaction in result]


@router.post(
    "/transactions/upload/bulk",
    tags=["transactions"],
    responses={
        status.HTTP_404_NOT_FOUND: {
            "model": Union[
                UserNotFoundExceptionDto,
                AccountNotFoundExceptionDto,
                CategoryNotFoundExceptionDto,
            ]
        },
    },
)
async def create_bulk_transactions(
    data: CreaeteBulkTransactionData,
) -> List[TransactionDto]:
    try:
        result = await transaction_service.create_bulk_transactions(data)
    except UserNotFoundException:
        raise APIUserNotFoundException()
    except AccountNotFoundException:
        raise APIAccountNotFoundException()
    except CategoryNotFoundException:
        raise APICategoryNotFoundException()
    return [TransactionDto(**asdict(transaction)) for transaction in result]


@router.delete(
    "/transactions/archive",
    tags=["transactions"],
    responses={
        status.HTTP_404_NOT_FOUND: {
            "model": Union[TransactionNotFoundExceptionDto, UserNotFoundExceptionDto]
        },
        status.HTTP_403_FORBIDDEN: {"model": AccessForbiddenExceptionDto},
    },
)
async def delete_transactions(data: DeleteTransactionsData) -> dict:
    try:
        await transaction_service.delete_transactions(data)
    except UserNotFoundException:
        raise APIUserNotFoundException()
    except TransactionNotFoundException:
        raise APITransactionNotFoundException()
    except AccessForbiddenException:
        raise APIAccessForbiddenException()

    return {"message": "Transactions archived successfully"}
