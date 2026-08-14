from sqlalchemy.orm import Session
from schemas import RegisterInput
from models import StudentModel, UserModel
from collections.abc import Callable
from datetime import datetime, timezone
from core.security import get_password_hash, verify_password, create_access_token
from typing import Any
duplicate_email: Callable[[Session, str], UserModel | None] = lambda the_data, email_to_check: the_data.query(UserModel).filter((UserModel.email) == email_to_check).first()
find_user_by_email: Callable[[Session, str], UserModel | None] = lambda the_data, email_to_check: the_data.query(UserModel).filter((UserModel.email) == email_to_check).first()


def register(user: RegisterInput, db: Session):
    check = duplicate_email(db, user.email)
    if check:
        return None 
    data = user.model_dump()
    data["password"] = get_password_hash(user.password)
    new_data = UserModel(**data)
    new_data_but_for_student = StudentModel(
        name = user.name,
        email = user.email
    )
    db.add(new_data)
    db.flush()
    db.add(new_data_but_for_student)
    db.commit()
    db.refresh(new_data)
    return new_data



def login(email:str, password:str, db: Session):
    user_login = find_user_by_email(db, email)
    if not user_login:
        return None 
    if not verify_password(password, user_login.password):
        return "WRONG PASSWORD SON"
    padload:dict[str,Any] = {
        "sub": str(user_login.id),
        "role": user_login.role,
        "iat": datetime.now(timezone.utc)
    }
    token = create_access_token(data=padload)
    return token
    