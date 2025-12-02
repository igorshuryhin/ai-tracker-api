from ai_tracker_api.category.models import CategoryResult
from ai_tracker_api.category.schemas import Category


def to_category_result(category: Category) -> CategoryResult:
    return CategoryResult(
        id=category.id,
        name=category.name,
        description=category.description,
        userId=category.userId,
        createdAt=category.createdAt,
        updatedAt=category.updatedAt,
    )
