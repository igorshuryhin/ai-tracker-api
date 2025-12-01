from cuid2 import Cuid
from sqlalchemy import DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ai_tracker_api.database.base import Base
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ai_tracker_api.account.schemas import BankAccount
    from ai_tracker_api.transaction.schemas import Transaction
    from ai_tracker_api.category.schemas import Category


class User(Base):
    __tablename__ = "user"

    id: Mapped[Cuid] = mapped_column(
        primary_key=True,
        default=Cuid().generate,
    )

    email: Mapped[str] = mapped_column(unique=True)
    firstName: Mapped[str]
    lastName: Mapped[str]

    accounts: Mapped[list["BankAccount"]] = relationship(
        "BankAccount", back_populates="user"
    )
    transactions: Mapped[list["Transaction"]] = relationship(
        "Transaction", back_populates="user"
    )
    categories: Mapped[list["Category"]] = relationship(
        "Category", back_populates="user"
    )

    createdAt: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    updatedAt: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
