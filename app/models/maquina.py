from sqlalchemy import Boolean, Integer, String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db import Base


class UsuarioMaquina(Base):
    __tablename__ = "usuario_maquinas"

    usuario_id: Mapped[int] = mapped_column(Integer, ForeignKey("usuarios.id"), primary_key=True)
    maquina_id: Mapped[int] = mapped_column(Integer, ForeignKey("maquinas.id"), primary_key=True)


class Maquina(Base):
    __tablename__ = "maquinas"

    id:          Mapped[int]       = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre:      Mapped[str]       = mapped_column(String(150), nullable=False)
    codigo:      Mapped[str]       = mapped_column(String(50), unique=True, nullable=False, index=True)
    area:        Mapped[str|None]  = mapped_column(String(100), nullable=True)
    descripcion: Mapped[str|None]  = mapped_column(Text, nullable=True)
    activa:      Mapped[bool]      = mapped_column(Boolean, default=True, nullable=False)

    def __repr__(self) -> str:
        return f"<Maquina id={self.id} codigo={self.codigo}>"