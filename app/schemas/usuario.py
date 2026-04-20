from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class UsuarioCreate(BaseModel):
    nombre: str
    email: str
    password: str
    rol: str = "OPERADOR"


class UsuarioResponse(BaseModel):
    id: int
    nombre: str
    email: str
    rol: str
    is_active: bool
    telegram_id: Optional[str] = None

    class Config:
        from_attributes = True


class LoginRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class GenerarTokenResponse(BaseModel):
    link: str
    token: str


class VincularTelegramRequest(BaseModel):
    token: str
    telegram_id: str