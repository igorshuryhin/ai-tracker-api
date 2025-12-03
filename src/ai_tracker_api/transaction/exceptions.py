from fastapi import status
from ai_tracker_api.transaction.enums import TransactionExceptionCode
from ai_tracker_api.shared.exceptions import APIException


class TransactionNotFoundException(Exception):
    def __init__(self):
        super().__init__("Transaction not found")


class TransactionAlreadyExistsException(Exception):
    def __init__(self):
        super().__init__("Transaction already exists")


class APITransactionNotFoundException(APIException):
    def __init__(self):
        super().__init__(
            code=TransactionExceptionCode.TRANSACTION_NOT_FOUND,
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Transaction not found",
        )


class APITransactionAlreadyExistsException(APIException):
    def __init__(self):
        super().__init__(
            code=TransactionExceptionCode.TRANSACTION_ALREADY_EXISTS,
            status_code=status.HTTP_409_CONFLICT,
            detail="Transaction already exists",
        )
