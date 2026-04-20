from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timezone, timedelta
from sqlalchemy import select
import secrets

from app.core.dependencies import get_current_user
from app.db import get_db
from app.models.usuario import Usuario
from app.schemas.usuario import (
    UsuarioCreate, UsuarioResponse, LoginRequest,
    TokenResponse, GenerarTokenResponse, VincularTelegramRequest
)
from app.services.usuario_service import UsuarioService

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])
service = UsuarioService()

TELEGRAM_BOT = "fallas_fabrica_bot"


@router.get("/", response_model=list[UsuarioResponse])
async def listar_usuarios(
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    from app.repositories.usuario_repository import UsuarioRepository
    repo = UsuarioRepository(db)
    return await repo.get_all()


@router.post("/register", response_model=UsuarioResponse, status_code=201)
async def registrar_usuario(data: UsuarioCreate, db: AsyncSession = Depends(get_db)):
    return await service.registrar(db, data)


@router.post("/login", response_model=TokenResponse)
async def login(data: LoginRequest, db: AsyncSession = Depends(get_db)):
    return await service.login(db, data.email, data.password)


@router.post("/{usuario_id}/generar-token-vinculacion", response_model=GenerarTokenResponse)
async def generar_token_vinculacion(
    usuario_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    from app.repositories.usuario_repository import UsuarioRepository
    repo = UsuarioRepository(db)
    usuario = await repo.get_by_id(usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    token = secrets.token_urlsafe(16)
    usuario.vinculacion_token = token
    usuario.token_expira_en = datetime.now(timezone.utc) + timedelta(minutes=10)
    await repo.update(usuario)

    link = f"https://t.me/{TELEGRAM_BOT}?start={token}"
    return GenerarTokenResponse(link=link, token=token)


@router.post("/vincular-telegram")
async def vincular_telegram(
    data: VincularTelegramRequest,
    db: AsyncSession = Depends(get_db),
):
    from app.repositories.usuario_repository import UsuarioRepository
    repo = UsuarioRepository(db)
    usuario = await repo.get_by_vinculacion_token(data.token)

    if not usuario:
        raise HTTPException(status_code=404, detail="Token inválido")

    if usuario.token_expira_en < datetime.now(timezone.utc):
        raise HTTPException(status_code=400, detail="Token expirado")

    usuario.telegram_id = data.telegram_id
    usuario.vinculacion_token = None
    usuario.token_expira_en = None
    await repo.update(usuario)

    return {"mensaje": f"Telegram vinculado correctamente al usuario {usuario.nombre}"}

@router.get("/by-telegram/{telegram_id}", response_model=UsuarioResponse)
async def obtener_por_telegram(
    telegram_id: str,
    db: AsyncSession = Depends(get_db),
):
    from app.repositories.usuario_repository import UsuarioRepository
    repo = UsuarioRepository(db)
    result = await db.execute(
        select(Usuario).where(Usuario.telegram_id == telegram_id)
    )
    usuario = result.scalar_one_or_none()
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario

    