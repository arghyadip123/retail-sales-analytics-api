import os
import tempfile
from fastapi.testclient import TestClient

test_db = tempfile.NamedTemporaryFile(delete=False)
test_db.close()
os.environ["DATABASE_URL"] = "sqlite:///" + test_db.name

from app.main import app
from app.database import init_db

init_db()
client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_and_report_sale():
    response = client.post("/sales", json={
        "external_id": "TEST-001",
        "sale_date": "2026-01-10",
        "store": "Demo Store",
        "product": "Rice",
        "category": "Grocery",
        "quantity": 2,
        "unit_price": 50
    })
    assert response.status_code == 201
    assert response.json()["total_amount"] == 100

    summary = client.get("/reports/summary").json()
    assert summary["total_sales"] == 1
    assert summary["total_revenue"] == 100
