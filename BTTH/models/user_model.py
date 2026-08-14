from core.database import Base
from sqlalchemy import Integer, String, Enum, Boolean
from sqlalchemy.orm import Mapped, mapped_column
import enum

class UserRole(str, enum.Enum):
    Student = "Student"
    Teacher = "Teacher"
    Admin = "Admin"
    

class UserModel(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(50), unique=True)
    password: Mapped[str] = mapped_column(String(255))
    role: Mapped[str] = mapped_column(Enum(UserRole), default=UserRole.Student)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    
    