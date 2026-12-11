# Retail Sales Analytics API

A Python backend project that imports retail sales data from CSV, validates and stores records, and exposes REST APIs and SQL-based sales reports.

## Features

- FastAPI REST API with interactive Swagger documentation
- SQLAlchemy ORM with SQLite for simple local setup
- CSV ingestion with required-column, date, numeric and duplicate-ID validation
- Create and list sales with optional filters and pagination
- SQL aggregation reports for summary KPIs, revenue by category and top products
- Pytest API tests

## API Documentation

The API is documented with Swagger UI. The screenshots below show the available endpoints and examples of how to use the main operations.

### Swagger API overview

![Swagger API overview](screenshots/swagger-api-overview.png)

### Create a sale

The `POST /sales` endpoint accepts a JSON request containing sale details.

![Create sale request body](screenshots/create-sale-request-body.png)

### Retrieve and filter sales

The `GET /sales` endpoint supports pagination with `limit` and `offset`, along with optional `store` and `category` filters.

![List sales query parameters](screenshots/list-sales-query-parameters.png)

### Import sales from CSV

The `POST /imports/sales-csv` endpoint accepts a CSV file using multipart form data.

![CSV import upload endpoint](screenshots/csv-import-upload-endpoint.png)

## Requirements

- Python 3.10+
- pip

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks activation, run the app using `.venv\Scripts\python.exe` instead.

## Run the API

```powershell
python -m uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs to explore the API.

## Import the sample CSV

1. Open `POST /imports/sales-csv` in Swagger.
2. Click **Try it out**.
3. Select `data/sample_sales.csv`.
4. Click **Execute**.

Then try `GET /reports/summary`, `GET /reports/revenue-by-category`, `GET /reports/top-products`, and `GET /sales`.

## Run tests

```powershell
python -m pytest -q
```

## Main endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/sales` | Add one sale |
| GET | `/sales` | List sales with filters and pagination |
| POST | `/imports/sales-csv` | Upload and import a CSV file |
| GET | `/reports/summary` | Total sales, revenue, units and average order value |
| GET | `/reports/revenue-by-category` | Revenue grouped by category |
| GET | `/reports/top-products` | Highest-revenue products |

## CSV format

Required columns: `external_id,sale_date,store,product,category,quantity,unit_price`.

The `external_id` field prevents the same sale from being imported more than once.

## Project structure

```text
retail_analytics_pipeline/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── services/
│       ├── importer.py
│       └── sales.py
├── data/sample_sales.csv
├── screenshots/
├── tests/test_api.py
├── requirements.txt
└── README.md
```

## Interview topics to understand

1. How FastAPI maps HTTP requests to Python functions.
2. How Pydantic validates incoming request data.
3. How SQLAlchemy maps Python classes to database tables.
4. How the CSV importer validates rows and detects duplicate IDs.
5. How SQL `GROUP BY`, `SUM`, `COUNT` and `AVG` produce reports.
6. How the tests verify the health endpoint and sales workflow.

## Scope note

The project uses SQLite by default for local development. AWS deployment, authentication and a frontend dashboard are not included.
