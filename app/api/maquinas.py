from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.dependencies import get_current_user
from app.db import get_db
from app.models.usuario import Usuario
from app.schemas.maquina import MaquinaCreate, MaquinaResponse, MaquinaUpdate
from app.schemas.usuario import UsuarioResponse
from app.services.maquina_service import MaquinaService

router = APIRouter(prefix="/maquinas", tags=["Maquinas"])
service = MaquinaService()


@router.get("/", response_model=list[MaquinaResponse])
async def listar_maquinas(
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    return await service.listar(db)


@router.get("/operador/{usuario_id}", response_model=list[MaquinaResponse])
async def listar_maquinas_por_operador(
    usuario_id: int,
    db: AsyncSession = Depends(get_db),
):
    return await service.listar_por_operador(db, usuario_id)


@router.get("/{maquina_id}", response_model=MaquinaResponse)
async def obtener_maquina(
    maquina_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    return await service.obtener(db, maquina_id)


@router.post("/", response_model=MaquinaResponse, status_code=201)
async def crear_maquina(
    data: MaquinaCreate,
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    return await service.crear(db, data)


@router.patch("/{maquina_id}", response_model=MaquinaResponse)
async def actualizar_maquina(
    maquina_id: int,
    data: MaquinaUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    return await service.actualizar(db, maquina_id, data)


@router.delete("/{maquina_id}", status_code=204)
async def eliminar_maquina(
    maquina_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    await service.eliminar(db, maquina_id)


@router.get("/{maquina_id}/operadores", response_model=list[UsuarioResponse])
async def listar_operadores_maquina(
    maquina_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    return await service.listar_operadores(db, maquina_id)


@router.post("/{maquina_id}/operadores/{usuario_id}", status_code=201)
async def asignar_operador_maquina(
    maquina_id: int,
    usuario_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    await service.asignar_operador(db, maquina_id, usuario_id)
    return {"mensaje": "Operador asignado correctamente"}


@router.delete("/{maquina_id}/operadores/{usuario_id}", status_code=200)
async def desasignar_operador_maquina(
    maquina_id: int,
    usuario_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: Usuario = Depends(get_current_user),
):
    await service.desasignar_operador(db, maquina_id, usuario_id)
    return {"mensaje": "Operador desasignado correctamente"}