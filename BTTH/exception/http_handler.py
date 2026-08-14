from fastapi import FastAPI, HTTPException
from fastapi.requests import Request
from fastapi.responses import JSONResponse
from typing import cast
from response import StandarResponse

def http_error(app: FastAPI):
    @app.exception_handler(HTTPException)
    def http_handler(request: Request, exc: HTTPException):
        if isinstance (exc.detail, dict):
            detail  = cast(dict[str, str], exc.detail)
            message = detail["message"]
            error = detail["error"]
        else: 
            message = "Lỗi xảy ra"
            error = exc.detail
        return JSONResponse(
            status_code=exc.status_code,
            content=StandarResponse[None](
                status_code=exc.status_code,
                data=None,
                error=error,
                message =message,
                path=request.url.path
            ).model_dump(mode="json")
        )
    