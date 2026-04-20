from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user
from app.db import get_db
from app.models.usuario import Usuario
from app.schemas.falla import FallaCreate, FallaResponse, FallaUpdate
from app.services.falla_service import FallaService

router = APIRouter(prefix="/fallas", tags=["Fallas"])
service = FallaService()


@router.get("/", response_model=list[FallaResponse])
async def listar_fallas(
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    return await service.listar(db)


@router.get("/{falla_id}", response_model=FallaResponse)
async def obtener_falla(
    falla_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    return await service.obtener(db, falla_id)


@router.post("/", response_model=FallaResponse, status_code=201)
async def crear_falla(
    data: FallaCreate,
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    return await service.crear(db, data, current_user.id)


@router.patch("/{falla_id}", response_model=FallaResponse)
async def actualizar_falla(
    falla_id: int,
    data: FallaUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    return await service.actualizar(db, falla_id, data)