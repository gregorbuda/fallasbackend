from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.falla import Falla
from app.repositories.falla_repository import FallaRepository
from app.schemas.falla import FallaCreate, FallaUpdate


class FallaService:
    def __init__(self):
        self.repo = FallaRepository()

    async def listar(self, db: AsyncSession) -> list[Falla]:
        return await self.repo.get_all(db)

    async def obtener(self, db: AsyncSession, falla_id: int) -> Falla:
        falla = await self.repo.get_by_id(db, falla_id)
        if not falla:
            raise HTTPException(status_code=404, detail="Falla no encontrada")
        return falla

    async def crear(self, db: AsyncSession, data: FallaCreate, operador_id: int) -> Falla:
        import uuid
        code = "FALLA-" + str(uuid.uuid4())[:8].upper()
        falla = Falla(
            code=code,
            description=data.description,
            priority=data.priority,
            maquina_id=data.maquina_id,
            operador_id=operador_id,
        )
        return await self.repo.create(db, falla)

    async def actualizar(self, db: AsyncSession, falla_id: int, data: FallaUpdate) -> Falla:
        falla = await self.obtener(db, falla_id)
        cambios = data.model_dump(exclude_none=True)
        if not cambios:
            raise HTTPException(status_code=400, detail="No hay campos para actualizar")
        return await self.repo.update(db, falla, cambios)