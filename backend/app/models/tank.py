from sqlalchemy import String, Integer, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class Tank(Base):
    __tablename__ = "tanks"

    id: Mapped[int] = mapped_column(primary_key=True)
    tank_code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    tank_type: Mapped[str] = mapped_column(String(10), nullable=False)  # FV / BBT
    capacity_liters: Mapped[int] = mapped_column(Integer, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
