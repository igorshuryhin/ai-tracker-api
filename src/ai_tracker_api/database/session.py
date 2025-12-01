from sqlalchemy.ext.asyncio import async_sessionmaker
from ai_tracker_api.database.engine import engine

async_session = async_sessionmaker(engine)
