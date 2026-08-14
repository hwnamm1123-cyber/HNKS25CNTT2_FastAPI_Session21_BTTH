from pydantic import BaseModel, EmailStr, Field, ConfigDict

class RegisterInput(BaseModel):
    name: str = Field(..., min_length=1)
    email: EmailStr
    password: str = Field(..., min_length=8)
    
class RegisterOutput(BaseModel):
    id: int
    email: str
    role: str 
    is_active: bool
    
    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True,
        extra="forbid"
    )