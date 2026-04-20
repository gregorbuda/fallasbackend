from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.falla import Falla


class FallaRepository:
    async def get_all(self, db: AsyncSession) -> list[Falla]:
        result = await db.execute(select(Falla))
        return list(result.scalars().all())

    async def get_by_id(self, db: AsyncSession, falla_id: int) -> Falla | None:
        return await db.get(Falla, falla_id)

    async def create(self, db: AsyncSession, falla: Falla) -> Falla:
        db.add(falla)
        await db.flush()
        await db.refresh(falla)
        return falla

    async def update(self, db: AsyncSession, falla: Falla, data: dict) -> Falla:
        for field, value in data.items():
            setattr(falla, field, value)
        await db.flush()
        await db.refresh(falla)
        return falla
