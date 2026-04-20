from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.maquina import Maquina
from app.models.usuario import Usuario
from app.repositories.maquina_repository import MaquinaRepository
from app.schemas.maquina import MaquinaCreate, MaquinaUpdate


class MaquinaService:
    def __init__(self):
        self.repo = MaquinaRepository()

    async def listar(self, db: AsyncSession) -> list[Maquina]:
        return await self.repo.get_all(db)

    async def obtener(self, db: AsyncSession, maquina_id: int) -> Maquina:
        maquina = await self.repo.get_by_id(db, maquina_id)
        if not maquina:
            raise HTTPException(status_code=404, detail="Máquina no encontrada")
        return maquina

    async def crear(self, db: AsyncSession, data: MaquinaCreate) -> Maquina:
        existing = await self.repo.get_by_codigo(db, data.codigo)
        if existing:
            raise HTTPException(status_code=400, detail="Ya existe una máquina con ese código")
        maquina = Maquina(
            nombre=data.nombre,
            codigo=data.codigo,
            area=data.area,
            descripcion=data.descripcion,
            activa=data.activa,
        )
        return await self.repo.create(db, maquina)

    async def actualizar(self, db: AsyncSession, maquina_id: int, data: MaquinaUpdate) -> Maquina:
        maquina = await self.obtener(db, maquina_id)
        cambios = data.model_dump(exclude_none=True)
        if not cambios:
            raise HTTPException(status_code=400, detail="No hay campos para actualizar")
        return await self.repo.update(db, maquina, cambios)

    async def eliminar(self, db: AsyncSession, maquina_id: int) -> None:
        maquina = await self.obtener(db, maquina_id)
        await self.repo.delete(db, maquina)

    async def asignar_operador(self, db: AsyncSession, maquina_id: int, usuario_id: int) -> None:
        await self.obtener(db, maquina_id)
        await self.repo.asignar_operador(db, maquina_id, usuario_id)

    async def desasignar_operador(self, db: AsyncSession, maquina_id: int, usuario_id: int) -> None:
        await self.obtener(db, maquina_id)
        await self.repo.desasignar_operador(db, maquina_id, usuario_id)

    async def listar_operadores(self, db: AsyncSession, maquina_id: int) -> list[Usuario]:
        await self.obtener(db, maquina_id)
        return await self.repo.get_operadores(db, maquina_id)
    
    async def listar_por_operador(self, db: AsyncSession, usuario_id: int) -> list[Maquina]:
        return await self.repo.get_by_operador(db, usuario_id)