from pydantic import BaseModel, EmailStr, Field, ConfigDict

class StudentInput(BaseModel):
    name: str = Field(..., min_length=1)
    email: EmailStr

class StudentUpdate(BaseModel):
    score: float = Field(..., gt=0)

class StudentOutput(BaseModel):
    id: int 
    name: str 
    email: str
    score: float 
    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True,
        extra="forbid"
    )