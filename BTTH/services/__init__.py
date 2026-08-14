from .auth_service import register, login
from .student_service import get_all, post_a_student, put_a_student_score, delete_stu

__all__ = ["register", "login", "get_all", "post_a_student", "put_a_student_score", "delete_stu"]