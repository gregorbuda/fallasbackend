from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class FallaCreate(BaseModel):
    description: str
    priority: str = "MEDIA"
    maquina_id: int


class FallaResponse(BaseModel):
    id: int
    code: str
    description: str
    priority: str
    status: str
    created_at: datetime
    maquina_id: int
    operador_id: int
    analista_id: Optional[int] = None

    class Config:
        from_attributes = True


class FallaUpdate(BaseModel):
    status: Optional[str] = None
    priority: Optional[str] = None
    analista_id: Optional[int] = None