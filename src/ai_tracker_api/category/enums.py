from enum import Enum


class CategoryExceptionCode(Enum):
    CATEGORY_NOT_FOUND = "category-not-found"
    CATEGORY_ALREADY_EXISTS = "category-already-exists"
