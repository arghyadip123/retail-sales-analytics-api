from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class SaleCreate(BaseModel):
    external_id: str = Field(min_length=1, max_length=80)
    sale_date: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$")
    store: str = Field(min_length=1, max_length=120)
    product: str = Field(min_length=1, max_length=160)
    category: str = Field(min_length=1, max_length=100)
    quantity: int = Field(gt=0)
    unit_price: float = Field(gt=0)


class SaleOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    external_id: str
    sale_date: str
    store: str
    product: str
    category: str
    quantity: int
    unit_price: float
    total_amount: float


class ImportResult(BaseModel):
    imported: int
    skipped: int
    errors: list[str]


class SummaryOut(BaseModel):
    total_sales: int
    total_revenue: float
    units_sold: int
    average_order_value: float
