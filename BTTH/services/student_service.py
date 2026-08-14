from sqlalchemy.orm import Session
from schemas import StudentInput, StudentUpdate
from models import StudentModel, UserModel, UserRole
from collections.abc import Callable

def get_all(db: Session):
    return db.query(StudentModel).all()

is_exists_email:Callable[[Session, str], UserModel | None] = lambda the_data, email_to_check: the_data.query(UserModel).filter(UserModel.email == email_to_check).first()
is_exists_email_but_in_student:Callable[[Session, str], StudentModel | None] = lambda the_data, email_to_check: the_data.query(StudentModel).filter(StudentModel.email == email_to_check).first()
def post_a_student(db: Session, student_in: StudentInput):
    check = is_exists_email(db, student_in.email)
    check_student = is_exists_email_but_in_student(db, student_in.email)
    if not check: 
        return None 
    if check.role != UserRole.Student:
        return " "
    if check_student:
        return " "

    new_data = StudentModel(**student_in.model_dump())
    db.add(new_data)
    db.commit()
    db.refresh(new_data)
    return new_data

find_student:Callable[[Session, int], StudentModel | None] = lambda the_data, id_student: the_data.query(StudentModel).filter(StudentModel.id==id_student).first()

def put_a_student_score(student_id: int,db: Session, student_update: StudentUpdate):
    data_update = find_student(db, student_id)
    if not data_update:
        return None 
    for key, value in student_update.model_dump(exclude_unset=True).items():
        setattr(data_update, key, value)
    
    db.commit()
    db.refresh(data_update)
    return data_update

def delete_stu(student_id: int,db: Session):
    data_to_delete = find_student(db, student_id)
    if not data_to_delete:
        return False
    db.delete(data_to_delete)
    db.commit()
    return True