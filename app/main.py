import logging
import os
import shutil
import tempfile
from fastapi import FastAPI, Depends, HTTPException, UploadFile, File, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.database import get_db, init_db
from app.schemas import SaleCreate, SaleOut, ImportResult
from app.services.sales import (
    create_sale, list_sales, get_summary, revenue_by_category, top_products
)
from app.services.importer import import_sales_csv

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO"),
    format="%(asctime)s %(levelname)s %(name)s %(message)s"
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Retail Sales Analytics API",
    description="A Python data-ingestion and reporting project for retail sales.",
    version="1.0.0"
)


@app.on_event("startup")
def startup():
    init_db()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/sales", response_model=SaleOut, status_code=201)
def add_sale(payload: SaleCreate, db: Session = Depends(get_db)):
    try:
        return create_sale(db, payload)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="external_id already exists")
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.get("/sales", response_model=list[SaleOut])
def get_sales(
    limit: int = Query(default=100, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
    store: str | None = None,
    category: str | None = None,
    db: Session = Depends(get_db)
):
    return list_sales(db, limit, offset, store, category)


@app.post("/imports/sales-csv", response_model=ImportResult)
async def upload_sales_csv(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Please upload a CSV file")
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as temp:
            temp_path = temp.name
            shutil.copyfileobj(file.file, temp)
        return import_sales_csv(db, temp_path)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
        await file.close()


@app.get("/reports/summary")
def sales_summary(db: Session = Depends(get_db)):
    return get_summary(db)


@app.get("/reports/revenue-by-category")
def category_report(db: Session = Depends(get_db)):
    return revenue_by_category(db)


@app.get("/reports/top-products")
def products_report(limit: int = Query(default=5, ge=1, le=50),
                    db: Session = Depends(get_db)):
    return top_products(db, limit)
