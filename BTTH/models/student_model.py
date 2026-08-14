from core.database import Base
from sqlalchemy import Integer, String, Float
from sqlalchemy.orm import Mapped, mapped_column

class StudentModel(Base):
    __tablename__ = "students"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    email: Mapped[str] = mapped_column(String(50), unique=True)
    score: Mapped[float] = mapped_column(Float(precision=2), nullable=True, default=0)
