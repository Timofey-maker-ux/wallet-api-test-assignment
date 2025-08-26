from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.routes import router
from app.db.schemas import APIException

app = FastAPI()


app.include_router(router)


@app.exception_handler(APIException)
async def api_exception_handler(request: Request, exc: APIException) -> JSONResponse:
    """
    Обработчик исключений APIException.

    Преобразует исключение в JSON-ответ с кодом статуса и структурой:
    {
        "result": False,
        "error_type": str,
        "error_message": str
    }

    Args:
        request: Исходный HTTP запрос
        exc: Исключение APIException с деталями ошибки

    Returns:
        JSONResponse с информацией об ошибке
    """
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "result": False,
            "error_type": exc.error_type,
            "error_message": exc.error_message,
        },
    )
