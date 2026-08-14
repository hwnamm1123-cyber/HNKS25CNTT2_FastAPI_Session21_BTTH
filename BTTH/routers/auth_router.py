from fastapi import APIRouter, status, HTTPException, Depends
from fastapi.requests import Request
from fastapi.security import OAuth2PasswordRequestForm
from schemas import RegisterInput, RegisterOutput, TokenResponse
from response import StandarResponse
from services import register, login
from core.database import database

router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

@router.post("/register", response_model=StandarResponse[RegisterOutput], status_code=status.HTTP_201_CREATED)
def register_in(request:Request, user_in: RegisterInput, db: database):
    check = register(user_in, db)
    if not check:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "message": "Email này đã bị trùng !",
            }
        )
    return StandarResponse(
        status_code=status.HTTP_201_CREATED,
        message="Tạo thành công người dùng !",
        data=check,
        path = request.url.path,
        error=None
    )
    
@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def login_a_user(request: Request, db: database, user_login: OAuth2PasswordRequestForm = Depends()):
    check = login(user_login.username, user_login.password, db)
    if not check:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Người dùng này chưa có tài khoản !",
            }
        )
    if check == "WRONG PASSWORD SON":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "message": "Tài khoản email hoặc mật khẩu bị sai !",
            }
        )
    return {
            "access_token": check,
            "token_type": "bearer"
        }