from .auth_router import router as AuRouter
from .user_router import router as UserRouter
from .student_router import router as StuRouter
__all__ = ["AuRouter", "UserRouter", "StuRouter"]