from sqlalchemy import Integer, String, Boolean, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, timezone
from app.db import Base


class Usuario(Base):
    __tablename__ = "usuarios"

    id:                  Mapped[int]           = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre:              Mapped[str]           = mapped_column(String(150))
    email:               Mapped[str]           = mapped_column(String(150), unique=True, index=True)
    password:            Mapped[str]           = mapped_column(String(255))
    rol:                 Mapped[str]           = mapped_column(String(20), default="OPERADOR")
    is_active:           Mapped[bool]          = mapped_column(Boolean, default=True)
    telegram_id:         Mapped[str|None]      = mapped_column(String(50), nullable=True, unique=True)
    vinculacion_token:   Mapped[str|None]      = mapped_column(String(100), nullable=True)
    token_expira_en:     Mapped[datetime|None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at:          Mapped[datetime]      = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )