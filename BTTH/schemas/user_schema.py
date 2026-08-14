from pydantic import BaseModel, ConfigDict

class UserResponse(BaseModel):
    name: str 
    email: str 
    role: str 
    is_active: bool
    
    model_config = ConfigDict(
        from_attributes=True,
        str_strip_whitespace=True,
        extra="forbid"
    )
