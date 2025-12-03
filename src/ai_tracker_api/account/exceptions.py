from fastapi import status
from ai_tracker_api.account.enums import AccountExceptionCode
from ai_tracker_api.shared.exceptions import APIException


class AccountNotFoundException(Exception):
    def __init__(self):
        super().__init__("Account not found")


class APIAccountNotFoundException(APIException):
    def __init__(self):
        super().__init__(
            code=AccountExceptionCode.ACCOUNT_NOT_FOUND,
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Account not found",
        )
