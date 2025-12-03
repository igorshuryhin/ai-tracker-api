from enum import Enum


class TransactionExceptionCode(Enum):
    TRANSACTION_NOT_FOUND = "transaction-not-found"
    TRANSACTION_ALREADY_EXISTS = "transaction-already-exists"
