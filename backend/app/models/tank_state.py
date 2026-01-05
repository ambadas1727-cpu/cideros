from sqlalchemy import Integer, Numeric, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base

class TankState(Base):
    __tablename__ = "tank_states"

    id: Mapped[int] = mapped_column(primary_key=True)
    tank_id: Mapped[int] = mapped_column(ForeignKey("tanks.id"), nullable=False)
    current_volume_liters: Mapped[float] = mapped_column(Numeric(10, 2), default=0)
    status: Mapped[str] = mapped_column(String(30), nullable=False)  # EMPTY / OCCUPIED
