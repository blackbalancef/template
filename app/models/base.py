from datetime import UTC, datetime
from uuid import UUID, uuid4

from sqlalchemy import UUID as SQLALCHEMY_UUID, String
from sqlalchemy import DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


def get_current_time():
    return datetime.now(UTC)


class BaseTable(Base):
    __abstract__ = True

    id: Mapped[UUID] = mapped_column(SQLALCHEMY_UUID, primary_key=True, default=uuid4)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=get_current_time)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=get_current_time,
        onupdate=get_current_time,
    )


class User(BaseTable):
    __tablename__ = 'users'

    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)
