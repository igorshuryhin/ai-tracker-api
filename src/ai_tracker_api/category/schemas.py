from cuid2 import Cuid
from sqlalchemy import DateTime, UniqueConstraint, func, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ai_tracker_api.database.base import Base
from datetime import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ai_tracker_api.user.schemas import User
    from ai_tracker_api.transaction.schemas import Transaction


class Category(Base):
    __tablename__ = "category"

    __table_args__ = (
        UniqueConstraint("userId", "name", name="unique_user_category_name"),
    )

    id: Mapped[Cuid] = mapped_column(primary_key=True, default=Cuid().generate)

    name: Mapped[str]
    description: Mapped[str]

    userId: Mapped[Cuid | None] = mapped_column(ForeignKey("user.id"), nullable=True)
    user: Mapped["User"] = relationship("User", back_populates="categories")

    transactions: Mapped[list["Transaction"]] = relationship(
        "Transaction", back_populates="category"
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
