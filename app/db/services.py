from decimal import Decimal
from typing import Union
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models import Wallet
from app.db.schemas import APIException


async def get_wallet(session: AsyncSession, wallet_id: Union[str, UUID]) -> Wallet:
    """
    Получить кошелек по ID.

    Args:
        session (AsyncSession): Сессия базы данных.
        wallet_id (UUID | str): Идентификатор кошелька.

    Returns:
        Wallet: Объект кошелька.

    Raises:
        APIException: Если кошелек не найден.
    """
    result = await session.execute(select(Wallet).where(Wallet.id == wallet_id))
    wallet = result.scalars().first()
    if not wallet:
        raise APIException(
            status_code=404, error_type="Not Found", error_message="Wallet not found"
        )
    return wallet


async def change_balance(
    session: AsyncSession,
    wallet_id: Union[str, UUID],
    operation_type: str,
    amount: Decimal,
) -> Decimal:
    """
    Изменить баланс кошелька (депозит или вывод).

    Args:
        session (AsyncSession): Сессия базы данных.
        wallet_id (UUID | str): Идентификатор кошелька.
        operation_type (str): Тип операции ("DEPOSIT" или "WITHDRAW").
        amount (Decimal): Сумма операции.

    Returns:
        Decimal: Новый баланс кошелька.

    Raises:
        APIException: Если кошелек не найден или недостаточно средств.
    """
    async with session.begin():
        result = await session.execute(
            select(Wallet).where(Wallet.id == wallet_id).with_for_update()
        )
        wallet = result.scalars().first()
        if not wallet:
            raise APIException(
                status_code=404,
                error_type="Not Found",
                error_message="Wallet not found",
            )

        if operation_type == "DEPOSIT":
            wallet.balance += amount  # type: ignore[assignment]
        elif operation_type == "WITHDRAW":
            if wallet.balance < amount:
                raise APIException(
                    status_code=402,
                    error_type="Payment Required",
                    error_message="Insufficient funds",
                )
            wallet.balance -= amount  # type: ignore[assignment]

        session.add(wallet)

    return wallet.balance  # type: ignore[return-value]
