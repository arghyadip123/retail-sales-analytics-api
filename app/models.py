from datetime import datetime
from sqlalchemy import String, Integer, Float, DateTime, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class Sale(Base):
    __tablename__ = "sales"
    __table_args__ = (UniqueConstraint("external_id", name="uq_sale_external_id"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    external_id: Mapped[str] = mapped_column(String(80), nullable=False)
    sale_date: Mapped[str] = mapped_column(String(10), index=True)
    store: Mapped[str] = mapped_column(String(120), index=True)
    product: Mapped[str] = mapped_column(String(160), index=True)
    category: Mapped[str] = mapped_column(String(100), index=True)
    quantity: Mapped[int] = mapped_column(Integer)
    unit_price: Mapped[float] = mapped_column(Float)
    total_amount: Mapped[float] = mapped_column(Float, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
