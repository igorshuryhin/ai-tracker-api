from fastapi import FastAPI
from ai_tracker_api.config.settings import settings
from fastapi.middleware.cors import CORSMiddleware
from ai_tracker_api.shared.exceptions import add_api_exception_handler
from ai_tracker_api.user.router import router as user_router
from ai_tracker_api.account.router import router as account_router
from ai_tracker_api.category.router import router as category_router
from ai_tracker_api.transaction.router import router as transaction_router
import ai_tracker_api.database.schemas  # noqa: F401 to register models

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user_router)
app.include_router(account_router)
app.include_router(category_router)
app.include_router(transaction_router)

add_api_exception_handler(app)
