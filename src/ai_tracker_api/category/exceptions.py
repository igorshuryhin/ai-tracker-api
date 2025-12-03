from fastapi import status
from ai_tracker_api.category.enums import CategoryExceptionCode
from ai_tracker_api.shared.exceptions import APIException


class CategoryNotFoundException(Exception):
    def __init__(self):
        super().__init__("Category not found")


class CategoryAlreadyExistsException(Exception):
    def __init__(self):
        super().__init__("Category already exists")


class APICategoryNotFoundException(APIException):
    def __init__(self):
        super().__init__(
            code=CategoryExceptionCode.CATEGORY_NOT_FOUND,
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )


class APICategoryAlreadyExistsException(APIException):
    def __init__(self):
        super().__init__(
            code=CategoryExceptionCode.CATEGORY_ALREADY_EXISTS,
            status_code=status.HTTP_409_CONFLICT,
            detail="Category already exists",
        )
