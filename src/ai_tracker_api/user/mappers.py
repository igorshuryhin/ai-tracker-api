from ai_tracker_api.user.models import UserResult, FullUserResult, UserWithRelations
from ai_tracker_api.user.schemas import User
from ai_tracker_api.account.mappers import to_account_result
from ai_tracker_api.category.mappers import to_category_result
from ai_tracker_api.transaction.mappers import to_transaction_result


def to_user_result(user: User) -> UserResult:
    return UserResult(
        id=user.id,
        firstName=user.firstName,
        lastName=user.lastName,
        email=user.email,
        createdAt=user.createdAt,
        updatedAt=user.updatedAt,
    )


def to_full_user_result(user_: User) -> FullUserResult:
    return FullUserResult(
        user=UserWithRelations(
            id=user_.id,
            firstName=user_.firstName,
            lastName=user_.lastName,
            email=user_.email,
            createdAt=user_.createdAt,
            updatedAt=user_.updatedAt,
            accounts=[to_account_result(account) for account in user_.accounts],
            categories=[to_category_result(category) for category in user_.categories],
            transactions=[
                to_transaction_result(transaction) for transaction in user_.transactions
            ],
        )
    )
