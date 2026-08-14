from fastapi import FastAPI, status
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from response import StandarResponse

def global_error(app: FastAPI):
    @app.exception_handler(Exception)
    def global_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=StandarResponse[None](
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                data=None,
                error="INTERNAL_SERVER_ERROR",
                message ="Lỗi liên quan đến máy chủ vui lòng chờ đợi !",
                path=request.url.path
            ).model_dump(mode="json")
        )
    