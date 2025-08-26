from uuid import UUID
from pydantic import BaseModel, condecimal, constr


class OperationRequest(BaseModel):
    """
    Запрос на операцию с кошельком.

    Атрибуты:
        operation_type (str): Тип операции ("DEPOSIT" или "WITHDRAW").
        amount (Decimal): Сумма операции (> 0).
    """

    operation_type: constr(
        strip_whitespace=True, to_upper=True, pattern="^(DEPOSIT|WITHDRAW)$"
    )
    amount: condecimal(gt=0)


class WalletResponse(BaseModel):
    """
    Ответ с информацией о кошельке.

    Атрибуты:
        id (UUID): Идентификатор кошелька.
        balance (Decimal): Текущий баланс кошелька.
    """

    id: UUID
    balance: condecimal()


class APIException(Exception):
    """
    Пользовательское исключение для ошибок API.

    Атрибуты:
        status_code (int): HTTP статус ошибки.
        error_type (str): Строковое описание типа ошибки.
        error_message (str): Сообщение ошибки для клиента.
    """

    def __init__(self, status_code: int, error_type: str, error_message: str) -> None:
        self.status_code = status_code
        self.error_type = error_type
        self.error_message = error_message
