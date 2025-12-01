from sqlalchemy.ext.asyncio import create_async_engine
from ai_tracker_api.config.settings import settings

engine = create_async_engine(settings.database_url)
