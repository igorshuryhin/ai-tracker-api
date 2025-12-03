import asyncio
import logging

from ai_tracker_api.user.seed import seed_users
from ai_tracker_api.account.seed import seed_accounts
from ai_tracker_api.category.seed import seed_categories
from ai_tracker_api.transaction.seed import seed_transactions
from ai_tracker_api.database.session import async_session

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


async def seed():
    async with async_session() as session:
        try:
            logger.info("Seeding users...")
            users = await seed_users(session)
            logger.info(f"Seeded {len(users)} users")
            await session.commit()

            logger.info("Seeding accounts...")
            accounts = await seed_accounts(session)
            logger.info(f"Seeded {len(accounts)} accounts")
            await session.commit()

            logger.info("Seeding categories...")
            categories = await seed_categories(session)
            logger.info(f"Seeded {len(categories)} categories")
            await session.commit()

            logger.info("Seeding transactions...")
            transactions = await seed_transactions(session)
            logger.info(f"Seeded {len(transactions)} transactions")
            await session.commit()

            logger.info("All seeding completed successfully!")
        except Exception as exception:
            logger.error(f"Error during seeding: {exception}", exc_info=True)
            await session.rollback()
            raise exception


async def main():
    await seed()


if __name__ == "__main__":
    asyncio.run(main())
