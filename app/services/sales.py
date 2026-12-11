from datetime import date
from sqlalchemy import select, func
from sqlalchemy.orm import Session
from app.models import Sale
from app.schemas import SaleCreate


def create_sale(db: Session, payload: SaleCreate) -> Sale:
    date.fromisoformat(payload.sale_date)
    sale = Sale(
        **payload.model_dump(),
        total_amount=round(payload.quantity * payload.unit_price, 2)
    )
    db.add(sale)
    db.commit()
    db.refresh(sale)
    return sale


def list_sales(db: Session, limit: int = 100, offset: int = 0,
               store: str | None = None, category: str | None = None):
    query = select(Sale).order_by(Sale.sale_date.desc(), Sale.id.desc())
    if store:
        query = query.where(Sale.store.ilike(f"%{store}%"))
    if category:
        query = query.where(Sale.category.ilike(f"%{category}%"))
    return list(db.scalars(query.offset(offset).limit(limit)).all())


def get_summary(db: Session):
    row = db.execute(
        select(
            func.count(Sale.id),
            func.coalesce(func.sum(Sale.total_amount), 0),
            func.coalesce(func.sum(Sale.quantity), 0),
            func.coalesce(func.avg(Sale.total_amount), 0)
        )
    ).one()
    return {
        "total_sales": int(row[0]),
        "total_revenue": round(float(row[1]), 2),
        "units_sold": int(row[2]),
        "average_order_value": round(float(row[3]), 2)
    }


def revenue_by_category(db: Session):
    rows = db.execute(
        select(Sale.category, func.sum(Sale.total_amount).label("revenue"))
        .group_by(Sale.category)
        .order_by(func.sum(Sale.total_amount).desc())
    ).all()
    return [{"category": r[0], "revenue": round(float(r[1]), 2)} for r in rows]


def top_products(db: Session, limit: int = 5):
    rows = db.execute(
        select(Sale.product, func.sum(Sale.quantity).label("units"),
               func.sum(Sale.total_amount).label("revenue"))
        .group_by(Sale.product)
        .order_by(func.sum(Sale.total_amount).desc())
        .limit(limit)
    ).all()
    return [
        {"product": r[0], "units_sold": int(r[1]), "revenue": round(float(r[2]), 2)}
        for r in rows
    ]
