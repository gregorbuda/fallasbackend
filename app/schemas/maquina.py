from pydantic import BaseModel
from typing import Optional


class MaquinaCreate(BaseModel):
    nombre: str
    codigo: str
    area: Optional[str] = None
    descripcion: Optional[str] = None
    activa: bool = True


class MaquinaUpdate(BaseModel):
    nombre: Optional[str] = None
    area: Optional[str] = None
    descripcion: Optional[str] = None
    activa: Optional[bool] = None


class MaquinaResponse(BaseModel):
    id: int
    nombre: str
    codigo: str
    area: Optional[str]
    descripcion: Optional[str]
    activa: bool

    class Config:
        from_attributes = True