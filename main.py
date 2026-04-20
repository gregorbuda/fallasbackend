from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.core.config import settings
from app.api.fallas import router as fallas_router
from app.api.usuarios import router as usuarios_router
from app.api.maquinas import router as maquinas_router
from app.db import engine, Base
import app.models.falla
import app.models.usuario
import app.models.maquina

app = FastAPI(title=settings.APP_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "https://purple-grass-079c0c20f.4.azurestaticapps.net",
        "https://purple-grass-079c0c20f-preview.eastus2.4.azurestaticapps.net",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(fallas_router)
app.include_router(usuarios_router)
app.include_router(maquinas_router)


@app.get("/")
def root():
    return {"mensaje": f"Bienvenido a {settings.APP_NAME}"}


# ENDPOINT TEMPORA