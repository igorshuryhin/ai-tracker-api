from dataclasses import asdict
from fastapi import APIRouter
from ai_tracker_api.user.dtos import FullUserDto, UserDto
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
)
async def create_user(data: CreateUserData) -> UserDto:
    result = await user_service.create_user(data)
    return UserDto(**asdict(result))


@router.get("/users/{id}", tags=["users"])
async def get_user(id: str) -> FullUserDto:
    result = await user_service.get_user_by_id(id)

    if not result:
        raise ValueError(f"User with id {id} not found.")

    return FullUserDto(**asdict(result))
