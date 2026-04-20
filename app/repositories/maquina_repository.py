from fastapi import HTTPException
from sqlalchemy import select, delete as sql_delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.maquina import Maquina, UsuarioMaquina
from app.models.usuario import Usuario


class MaquinaRepository:
    async def get_all(self, db: AsyncSession) -> list[Maquina]:
        result = await db.execute(select(Maquina))
        return list(result.scalars().all())

    async def get_by_id(self, db: AsyncSession, maquina_id: int) -> Maquina | None:
        return await db.get(Maquina, maquina_id)

    async def get_by_codigo(self, db: AsyncSession, codigo: str) -> Maquina | None:
        result = await db.execute(select(Maquina).where(Maquina.codigo == codigo))
        return result.scalar_one_or_none()

    async def create(self, db: AsyncSession, maquina: Maquina) -> Maquina:
        db.add(maquina)
        await db.flush()
        await db.refresh(maquina)
        return maquina

    async def update(self, db: AsyncSession, maquina: Maquina, data: dict) -> Maquina:
        for field, value in data.items():
            setattr(maquina, field, value)
        await db.flush()
        await db.refresh(maquina)
        return maquina

    async def delete(self, db: AsyncSession, maquina: Maquina) -> None:
        await db.execute(sql_delete(UsuarioMaquina).where(UsuarioMaquina.maquina_id == maquina.id))
        await db.delete(maquina)
        await db.flush()

    async def asignar_operador(self, db: AsyncSession, maquina_id: int, usuario_id: int) -> None:
        existing = await db.get(UsuarioMaquina, (usuario_id, maquina_id))
        if existing:
            raise HTTPException(status_code=400, detail="El operador ya está asignado a esta máquina")
        relacion = UsuarioMaquina(usuario_id=usuario_id, maquina_id=maquina_id)
        db.add(relacion)
        await db.flush()

    async def desasignar_operador(self, db: AsyncSession, maquina_id: int, usuario_id: int) -> None:
        relacion = await db.get(UsuarioMaquina, (usuario_id, maquina_id))
        if not relacion:
            raise HTTPException(status_code=404, detail="El operador no está asignado a esta máquina")
        await db.delete(relacion)
        await db.flush()

    async def get_operadores(self, db: AsyncSession, maquina_id: int) -> list[Usuario]:
        result = await db.execute(
            select(Usuario).join(UsuarioMaquina).where(UsuarioMaquina.maquina_id == maquina_id)
        )
        return list(result.scalars().all())

    async def get_by_operador(self, db: AsyncSession, usuario_id: int) -> list[Maquina]:
        result = await db.execute(
            select(Maquina)
            .join(UsuarioMaquina)
            .where(UsuarioMaquina.usuario_id == usuario_id)
        )
        return list(result.scalars().all())