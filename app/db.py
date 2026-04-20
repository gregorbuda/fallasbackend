from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from app.core.config import settings

# Equivalente al DbContext en Entity Framework
engine = create_async_engine(settings.DATABASE_URL, echo=True)

# Equivalente a IDbContextFactory en .NET
AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Base para todos los modelos — equivalente a DbContext en EF
class Base(DeclarativeBase):
    pass

# Dependency — equivalente a inyectar el DbContext en un controlador
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise