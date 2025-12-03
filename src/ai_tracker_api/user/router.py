from dataclasses import asdict
from fastapi import APIRouter, status
from ai_tracker_api.user.dtos import (
    FullUserDto,
    UserDto,
    UserAlreadyExistsExceptionDto,
    UserNotFoundExceptionDto,
)
from ai_tracker_api.user.exceptions import (
    UserAlreadyExistsException,
    UserNotFoundException,
    APIUserAlreadyExistsException,
    APIUserNotFoundException,
)
from ai_tracker_api.user.models import CreateUserData
from ai_tracker_api.user import service as user_service


router = APIRouter()


@router.get(
    "/users",
    tags=["users"],
)
async def get_users() -> list[UserDto]:
    result = await user_service.get_all_users()
    return [UserDto(**asdict(user)) for user in result]


@router.post(
    "/users",
    tags=["users"],
    responses={
        status.HTTP_409_CONFLICT: {"model": UserAlreadyExistsExceptionDto},
    },
)
async def create_user(data: CreateUserData) -> UserDto:
    try:
        result = await user_service.create_user(data)
    except UserAlreadyExistsException:
        raise APIUserAlreadyExistsException()

    return UserDto(**asdict(result))


@router.get(
    "/users/{id}",
    tags=["users"],
    responses={
        status.HTTP_404_NOT_FOUND: {"model": UserNotFoundExceptionDto},
    },
)
async def get_user(id: str) -> FullUserDto:
    try:
        result = await user_service.get_user_by_id(id)
    except UserNotFoundException:
        raise APIUserNotFoundException()

    return FullUserDto(**asdict(result))
