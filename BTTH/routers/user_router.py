from fastapi import APIRouter, status, Depends
from fastapi.requests import Request

from response import StandarResponse
from schemas import RegisterOutput

from models import UserModel

from dependencies.auth import get_current_user
router = APIRouter(
    prefix="/user",
    tags=["User"]
)

@router.get("/me", response_model=StandarResponse[RegisterOutput], status_code=status.HTTP_200_OK)
def get_infor_of_you(request: Request, User: UserModel = Depends(get_current_user)):
    return StandarResponse(
        status_code=status.HTTP_200_OK,
        message="Thông tin chi tiết của người dùng",
        data=User,
        error=None,
        path=request.url.path
    )