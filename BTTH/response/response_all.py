from pydantic import BaseModel, Field
from typing import TypeVar, Generic
from datetime import datetime, timezone
T = TypeVar("T")

class StandarResponse(BaseModel, Generic[T]):
    status_code: int 
    message: str 
    error: str | list[dict[str, str]] | None
    data: T | None 
    path: str 
    timestamp: datetime = Field(default=datetime.now(timezone.utc))