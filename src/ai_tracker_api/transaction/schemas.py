from cuid2 import Cuid
from sqlalchemy import DateTime, func, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ai_tracker_api.database.base import Base
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ai_tracker_api.account.schemas import BankAccount
    from ai_tracker_api.user.schemas import User
    from ai_tracker_api.category.schemas import Category


class Transaction(Base):
    __tablename__ = "transaction"

    id: Mapped[str] = mapped_column(
        primary_key=True,
        default=Cuid().generate,
    )

    date: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    amount: Mapped[float]
    description: Mapped[str]
    descriptionPrettified: Mapped[str | None] = mapped_column(nullable=True)
    merchant: Mapped[str | None] = mapped_column(nullable=True)

    account: Mapped["BankAccount"] = relationship(
        "BankAccount", back_populates="transactions"
    )
    accountId: Mapped[str] = mapped_column(
        ForeignKey("bank_account.id", ondelete="CASCADE")
    )

    categoryId: Mapped[str | None] = mapped_column(
        ForeignKey("category.id", ondelete="SET NULL"), nullable=True
    )
    category: Mapped["Category"] = relationship(
        "Category", back_populates="transactions"
    )

    userId: Mapped[str] = mapped_column(ForeignKey("user.id", ondelete="CASCADE"))
    user: Mapped["User"] = relationship("User", back_populates="transactions")

    createdAt: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updatedAt: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
