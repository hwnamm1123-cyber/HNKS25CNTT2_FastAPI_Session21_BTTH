from fastapi import FastAPI, status
from fastapi.requests import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from response import StandarResponse
from typing import cast


def validate_error(app: FastAPI):
    @app.exception_handler(RequestValidationError)
    def validate_handler(request: Request, exc: RequestValidationError):
        error = cast(list[dict[str, str]], exc.errors())
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content=StandarResponse[None](
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                data=None,
                error=error,
                message ="Lỗi liên quan đến dữ liệu không phù hợp và dữ liệu thiếu !",
                path=request.url.path
            ).model_dump(mode="json")
        )
    