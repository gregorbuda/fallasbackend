from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.usuario import Usuario


class UsuarioRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[Usuario]:
        result = await self.db.execute(select(Usuario))
        return result.scalars().all()

    async def get_by_id(self, id: int) -> Usuario | None:
        result = await self.db.execute(
            select(Usuario).where(Usuario.id == id)
        )
        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> Usuario | None:
        result = await self.db.execute(
            select(Usuario).where(Usuario.email == email)
        )
        return result.scalar_one_or_none()

    async def get_by_vinculacion_token(self, token: str) -> Usuario | None:
        result = await self.db.execute(
            select(Usuario).where(Usuario.vinculacion_token == token)
        )
        return result.scalar_one_or_none()

    async def create(self, usuario: Usuario) -> Usuario:
        self.db.add(usuario)
        await self.db.flush()
        await self.db.refresh(usuario)
        return usuario

    async def update(self, usuario: Usuario) -> Usuario:
        await self.db.flush()
        await self.db.refresh(usuario)
        return usuario