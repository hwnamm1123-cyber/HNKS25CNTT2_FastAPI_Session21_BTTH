from fastapi import APIRouter, status, HTTPException, Depends
from fastapi.requests import Request

from response import StandarResponse
from schemas import StudentOutput, StudentInput, StudentUpdate
from services import get_all, post_a_student, put_a_student_score, delete_stu
from models import UserModel
from core.database import database
from dependencies.auth import require_roles

router = APIRouter(
    prefix="/student",
    tags=["Student"]
)
@router.get("/", response_model=StandarResponse[list[StudentOutput]], status_code=status.HTTP_200_OK)
def get_all_student(reuqets: Request, db:database, current_user: UserModel  = Depends(require_roles(["Admin", "Teacher"]))):
    return StandarResponse(
        status_code=status.HTTP_200_OK,
        message="Danh sách sinh viên",
        error=None,
        data=get_all(db),
        path=reuqets.url.path
    )
@router.post("/", response_model=StandarResponse[StudentOutput], status_code=status.HTTP_201_CREATED)
def create_a_student(request: Request, student_input: StudentInput, db:database, current_user: UserModel = Depends(require_roles(["Admin"]))):
    check = post_a_student(db, student_input)
    if  not check:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "message": "Email này không tồn tại",
                "error": "This Email NOT Exsists !"
            }
        )
    if check == "DUPLICATE EMAIL":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "message": "Email này tồn tại trong học sinh !",
                "error": "This Email is Exsists !"
            }
        )
    if check == "NOT A STUDENT MAN":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "message": "tài khoản này không thuộc vai trò học sinh ;-; !",
                "error": "This account is not right role :Đ!"
            }
        )
    return StandarResponse(
        status_code=status.HTTP_201_CREATED,
        message="Thêm mới học sinh thành công",
        data=check,
        error=None,
        path=request.url.path
    )

@router.put("/{student_id}/score", response_model=StandarResponse[StudentOutput], status_code=status.HTTP_200_OK)
def update_student_score(request: Request,student_id: int,update_data: StudentUpdate , db:database, current_user: UserModel = Depends(require_roles(["Admin", "Teacher"]))):
    check = put_a_student_score(student_id,db, update_data)
    if not check:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Không tìm thấy tài khoản học sinh này!",
                "error": "This account is not Exists!"
            }
        )
    return StandarResponse(
        status_code=status.HTTP_200_OK,
        message="Cập nhật điểm thành công !",
        data=check,
        error=None,
        path=request.url.path
    )
    
@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_the_student(request: Request, student_id: int, db: database, curren_user: UserModel = Depends(require_roles(["Admin"]))):
    check = delete_stu(student_id, db)
    if not check:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "message": "Không tìm thấy tài khoản học sinh này!",
                "error": "This account is not Exists!"
            }
        )
    return