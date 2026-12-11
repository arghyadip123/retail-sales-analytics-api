import csv
from datetime import date
from pathlib import Path
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models import Sale

REQUIRED_COLUMNS = {
    "external_id", "sale_date", "store", "product",
    "category", "quantity", "unit_price"
}


def import_sales_csv(db: Session, file_path: str):
    imported, skipped, errors = 0, 0, []
    with Path(file_path).open("r", newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames or not REQUIRED_COLUMNS.issubset(set(reader.fieldnames)):
            raise ValueError("CSV is missing required columns: " + ", ".join(sorted(REQUIRED_COLUMNS)))

        for line_number, row in enumerate(reader, start=2):
            try:
                external_id = row["external_id"].strip()
                if not external_id:
                    raise ValueError("external_id is empty")
                existing = db.scalar(select(Sale).where(Sale.external_id == external_id))
                if existing:
                    skipped += 1
                    continue

                sale_date = date.fromisoformat(row["sale_date"].strip())
                quantity = int(row["quantity"])
                unit_price = float(row["unit_price"])
                if quantity <= 0 or unit_price <= 0:
                    raise ValueError("quantity and unit_price must be positive")

                sale = Sale(
                    external_id=external_id,
                    sale_date=sale_date.isoformat(),
                    store=row["store"].strip(),
                    product=row["product"].strip(),
                    category=row["category"].strip(),
                    quantity=quantity,
                    unit_price=unit_price,
                    total_amount=round(quantity * unit_price, 2)
                )
                if not all([sale.store, sale.product, sale.category]):
                    raise ValueError("store, product and category are required")
                db.add(sale)
                db.flush()
                imported += 1
            except Exception as exc:
                db.rollback()
                errors.append(f"Line {line_number}: {exc}")
        db.commit()
    return {"imported": imported, "skipped": skipped, "errors": errors}
