from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import hash_password, verify_password, create_token
from app.models.usuario import Usuario
from app.repositories.usuario_repository import UsuarioRepository
from app.schemas.usuario import UsuarioCreate, TokenResponse


class UsuarioService:

    def __init__(self):
        pass

    async def registrar(self, db: AsyncSession, data: UsuarioCreate) -> Usuario:
        repo = UsuarioRepository(db)
        existing = await repo.get_by_email(data.email)
        if existing:
            raise HTTPException(status_code=400, detail="Email ya registrado")
        usuario = Usuario(
            nombre=data.nombre,
            email=data.email,
            password=hash_password(data.password),
            rol=data.rol,
        )
        return await repo.create(usuario)

    async def login(self, db: AsyncSession, email: str, password: str) -> TokenResponse:
        repo = UsuarioRepository(db)
        usuario = await repo.get_by_email(email)
        if not usuario or not verify_password(password, usuario.password):
            raise HTTPException(status_code=401, detail="Credenciales inválidas")
        token = create_token({"sub": str(usuario.id), "email": usuario.email})
        return TokenResponse(access_token=token)