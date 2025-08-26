from sqlalchemy import Column, Numeric
from sqlalchemy.dialects.postgresql import UUID
import uuid

from app.db.database import Base


class Wallet(Base):
    """
    Модель кошелька.

    Атрибуты:
        id (UUID): Уникальный идентификатор кошелька.
        balance (Decimal): Текущий баланс кошелька.
    """

    __tablename__ = "wallets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    balance = Column(Numeric(12, 2), nullable=False, default=0)
