from dataclasses import asdict
from fastapi import APIRouter
from ai_tracker_api.transaction.dtos import TransactionDto
from ai_tracker_api.transaction.models import (
    CreaeteBulkTransactionData,
    DeleteTransactionsData,
    FilterTransaction,
)
from ai_tracker_api.transaction import service as transaction_service
from typing import List


router = APIRouter()


@router.post(
    "/transactions",
    tags=["transactions"],
)
async def get_transactions(data: FilterTransaction) -> List[TransactionDto]:
    result = await transaction_service.get_transactions(data)
    return [TransactionDto(**asdict(transaction)) for transaction in result]


@router.post(
    "/transactions/upload/bulk",
    tags=["transactions"],
)
async def create_bulk_transactions(
    data: CreaeteBulkTransactionData,
) -> List[TransactionDto]:
    result = await transaction_service.create_bulk_transactions(data)
    return [TransactionDto(**asdict(transaction)) for transaction in result]


@router.delete(
    "/transactions/archive",
    tags=["transactions"],
)
async def delete_transactions(data: DeleteTransactionsData) -> dict:
    await transaction_service.delete_transactions(data)

    return {"message": "Transactions archived successfully"}
