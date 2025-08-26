from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
import uuid

from app.db.database import get_db
from app.db.schemas import OperationRequest, WalletResponse
from app.db.services import get_wallet, change_balance


router = APIRouter()


@router.post("/api/v1/wallets/{wallet_id}/operation", response_model=WalletResponse)
async def wallet_operation(
    wallet_id: uuid.UUID,
    operation: OperationRequest,
    session: AsyncSession = Depends(get_db),
) -> WalletResponse:
    """
    Выполнить операцию с кошельком (депозит или вывод).

    Args:
        wallet_id (UUID): Идентификатор кошелька.
        operation (OperationRequest): Операция с типом и суммой.
        session (AsyncSession): Сессия базы данных.

    Returns:
        WalletResponse: Обновленный баланс кошелька.
    """
    balance = await change_balance(
        session, wallet_id, operation.operation_type, operation.amount
    )
    return WalletResponse(id=wallet_id, balance=balance)


@router.get("/api/v1/wallets/{wallet_id}", response_model=WalletResponse)
async def wallet_balance(
    wallet_id: uuid.UUID, session: AsyncSession = Depends(get_db)
) -> WalletResponse:
    """
    Получить баланс кошелька.

    Args:
        wallet_id (UUID): Идентификатор кошелька.
        session (AsyncSession): Сессия базы данных.

    Returns:
        WalletResponse: Баланс кошелька.
    """
    wallet = await get_wallet(session, wallet_id)
    return WalletResponse(id=wallet.id, balance=wallet.balance)
