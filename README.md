# Retail Sales Analytics API

A Python backend project for retail sales data ingestion and analytics. It imports retail sales CSV files, validates records, stores them in a relational database, exposes REST APIs, and generates SQL-based reports.

## Features

- REST API built with FastAPI
- SQLAlchemy ORM and SQLite database
- CSV ingestion with schema checks and date/number validation
- Duplicate-record detection using `external_id`
- Sales creation and listing endpoints
- Filters and pagination
- SQL aggregation reports: revenue by category, top products, and summary KPIs
- HTTP error responses and logging
- Automated API tests using Pytest
- Interactive API documentation at `/docs`

## Requirements

- Python 3.10+
- pip

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks virtual-environment activation, run the app using `.venv\Scripts\python.exe` instead.

## Run the API

```powershell
python -m uvicorn app.main:app --reload
```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to explore and test the API.

## Import the sample CSV

In the Swagger page:

1. Open `POST /imports/sales-csv`.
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
| POST | `/imports/sales-csv` | Upload and import a CSV |
| GET | `/reports/summary` | Total sales, revenue, units, and average order value |
| GET | `/reports/revenue-by-category` | Revenue grouped by category |
| GET | `/reports/top-products` | Highest-revenue products |

## CSV format

Required columns:

```text
external_id,sale_date,store,product,category,quantity,unit_price
```

The `external_id` field helps prevent importing the same sale more than once.

## Project structure

```text
retail-sales-analytics-api/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── services/
│       ├── importer.py
│       └── sales.py
├── data/
│   └── sample_sales.csv
├── tests/
│   └── test_api.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Interview preparation

Be ready to explain:

1. How FastAPI maps HTTP requests to Python functions.
2. How Pydantic validates incoming request data.
3. How SQLAlchemy maps Python classes to database tables.
4. How the CSV importer validates rows and detects duplicate IDs.
5. How SQL `GROUP BY`, `SUM`, `COUNT`, and `AVG` produce reports.
6. How automated tests verify the health endpoint and sales workflow.

## Scope

This project uses SQLite for local development. It does not currently include AWS deployment, authentication, or a frontend dashboard. List technologies on your CV only when you can explain and demonstrate your use of them.
