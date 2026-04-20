from sqlalchemy import Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime, timezone
from typing import TYPE_CHECKING
from app.db import Base

if TYPE_CHECKING:
    from app.models.maquina import Maquina
    from app.models.usuario import Usuario


class Falla(Base):
    __tablename__ = "fallas"

    id:          Mapped[int]       = mapped_column(Integer, primary_key=True, autoincrement=True)
    code:        Mapped[str]       = mapped_column(String(20), unique=True, index=True)
    description: Mapped[str]       = mapped_column(Text)
    priority:    Mapped[str]       = mapped_column(String(20), default="MEDIA")
    status:      Mapped[str]       = mapped_column(String(20), default="PENDIENTE")
    created_at:  Mapped[datetime]  = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )
    maquina_id:   Mapped[int]        = mapped_column(Integer, ForeignKey("maquinas.id"), nullable=False)
    operador_id:  Mapped[int]        = mapped_column(Integer, ForeignKey("usuarios.id"), nullable=False)
    analista_id:  Mapped[int|None]   = mapped_column(Integer, ForeignKey("usuarios.id"), nullable=True)

    maquina:  Mapped["Maquina"]        = relationship("Maquina", lazy="noload", foreign_keys=[maquina_id])
    operador: Mapped["Usuario"]        = relationship("Usuario", lazy="noload", foreign_keys=[operador_id])
    analista: Mapped["Usuario|None"]   = relationship("Usuario", lazy="noload", foreign_keys=[analista_id])

    def __repr__(self) -> str:
        return f"<Falla id={self.id} status={self.status}>"