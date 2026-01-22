Backend Developer Technical Assessment

Overview
--------
This project implements a Dockerized data pipeline consisting of three services:

- Flask Mock Server — Serves mock customer data from a JSON file
- FastAPI Pipeline Service — Ingests data from Flask and stores it in PostgreSQL
- PostgreSQL — Persists customer data

Data Flow:
Flask (JSON API) → FastAPI (Ingestion) → PostgreSQL → FastAPI (Query APIs)


Tech Stack
----------
- Python 3.10+
- Flask
- FastAPI
- PostgreSQL 15
- SQLAlchemy
- Docker & Docker Compose


Project Structure
-----------------
project-root/
├── docker-compose.yml
├── README.txt

├── mock-server/
│   ├── app.py
│   ├── data/
│   │   └── customers.json
│   ├── Dockerfile
│   └── requirements.txt

└── pipeline-service/
    ├── main.py
    ├── database.py
    ├── models/
    │   └── customer.py
    ├── services/
    │   └── ingestion.py
    ├── Dockerfile
    └── requirements.txt


Prerequisites
--------------
- Docker Desktop (running)
- Docker Compose
- Git

Verify Docker:

docker --version
docker-compose --version


Setup & Run
-----------
From the project root directory:

1. Build Images
   docker-compose build

2. Start All Services
   docker-compose up -d

3. Verify Running Containers
   docker ps

Expected containers:
- backend-docker-postgres-1
- backend-docker-mock-server-1
- backend-docker-pipeline-service-1


API Endpoints
-------------

Flask Mock Server (Port 5000)

Health Check
GET /api/health

Example:
curl http://localhost:5000/api/health


Get Customers (Paginated)
GET /api/customers?page=1&limit=5

Example:
curl "http://localhost:5000/api/customers?page=1&limit=5"

Response format:
{
  "data": [...],
  "total": 25,
  "page": 1,
  "limit": 5
}


Get Single Customer
GET /api/customers/{customer_id}

Example:
curl http://localhost:5000/api/customers/CUST001

Returns 404 if customer is not found.


FastAPI Pipeline Service (Port 8000)

Swagger UI:
http://localhost:8000/docs


Ingest Data
POST /api/ingest

Example:
curl -X POST http://localhost:8000/api/ingest

Response:
{
  "status": "success",
  "records_processed": 25
}


Get Customers from Database (Paginated)
GET /api/customers?page=1&limit=5

Example:
curl "http://localhost:8000/api/customers?page=1&limit=5"


Get Single Customer from Database
GET /api/customers/{customer_id}

Example:
curl http://localhost:8000/api/customers/CUST001

Returns 404 if customer is not found.


Database
--------
- PostgreSQL 15
- Database: customer_db
- Table: customers
- Primary Key: customer_id

Schema:
- customer_id (VARCHAR(50), PK)
- first_name (VARCHAR(100), NOT NULL)
- last_name (VARCHAR(100), NOT NULL)
- email (VARCHAR(255), NOT NULL)
- phone (VARCHAR(20))
- address (TEXT)
- date_of_birth (DATE)
- account_balance (DECIMAL(15,2))
- created_at (TIMESTAMP)


Notes
-----
- Flask loads customer data from a JSON file (not hardcoded)
- FastAPI automatically fetches all paginated data from Flask
- Upsert logic updates existing customers
- Database connection uses environment variables
- All services are fully Dockerized


Stop Services
--------------
docker-compose down


Clean Rebuild (Optional)
------------------------
docker-compose down
docker-compose build --no-cache
docker-compose up -d


Submission Checklist
--------------------
[ ✔ ] All 3 services start with docker-compose
[ ✔ ] Flask serves paginated data from JSON
[ ✔ ] FastAPI ingests and upserts data
[ ✔ ] PostgreSQL stores customer data
[ ✔ ] All required endpoints implemented
[ ✔ ] README with setup and usage instructions
[ ✔ ] No hardcoded credentials in application code
