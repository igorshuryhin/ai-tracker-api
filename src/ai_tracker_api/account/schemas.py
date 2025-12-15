from cuid2 import Cuid
from sqlalchemy import DateTime, func, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ai_tracker_api.database.base import Base
from datetime import datetime
from enum import StrEnum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ai_tracker_api.transaction.schemas import Transaction


class AccountType(StrEnum):
    SAVINGS = "Savings"
    CHECKING = "Checking"
    CREDIT_CARD = "Credit Card"
    INVESTMENT = "Investment"


class BankAccount(Base):
    __tablename__ = "bank_account"

    id: Mapped[str] = mapped_column(
        primary_key=True,
        default=Cuid().generate,
    )

    name: Mapped[str]
    type: Mapped[AccountType]

    balance: Mapped[float] = mapped_column(default=0.0)

    institution: Mapped[str]

    userId: Mapped[str] = mapped_column(ForeignKey("user.id", ondelete="CASCADE"))
    user = relationship("User", back_populates="accounts")

    transactions: Mapped[list["Transaction"]] = relationship(
        "Transaction", back_populates="account"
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
