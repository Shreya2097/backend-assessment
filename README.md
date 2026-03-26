# Backend Developer Technical Assessment

##  Overview

This project implements a complete **data pipeline** using a microservices architecture with Docker.

It demonstrates:

* Mock data serving using Flask
* Data ingestion using FastAPI with pagination handling
* Data storage in PostgreSQL with upsert functionality

###  Data Flow

Flask API → FastAPI (Ingestion Pipeline) → PostgreSQL → API Response

---

##  Tech Stack

* **Flask** – Mock customer data server
* **FastAPI** – Data ingestion & API layer
* **PostgreSQL** – Relational database
* **dlt** – Data loading with upsert support
* **SQLAlchemy** – ORM for database interaction
* **Docker & Docker Compose** – Containerization

---

##  How to Run

### Prerequisites

* Docker Desktop (running)
* Docker Compose

### Steps

```bash
# Clone the repository
git clone <your-repo-link>
cd project-root

# Start all services
docker-compose up -d --build
```

 Wait 20–30 seconds for all services to initialize.

---

##  Services

| Service           | Port | Description            |
| ----------------- | ---- | ---------------------- |
| Flask Mock Server | 5000 | Serves customer data   |
| FastAPI Pipeline  | 8000 | Ingests & exposes data |
| PostgreSQL        | 5432 | Database               |

---

##  API Endpoints

###  Flask Mock Server (Port 5000)

* `GET /api/customers?page=1&limit=5`
  → Returns paginated customer list

* `GET /api/customers/{id}`
  → Returns single customer

* `GET /api/health`
  → Health check

---

###  FastAPI Pipeline (Port 8000)

* `POST /api/ingest`
  → Fetches all data from Flask API and stores in PostgreSQL

* `GET /api/customers?page=1&limit=5`
  → Returns paginated data from database

* `GET /api/customers/{id}`
  → Returns single customer or 404

---

##  Testing

```bash
# Test Flask API
curl http://localhost:5000/api/customers?page=1&limit=5

# Trigger ingestion
curl -X POST http://localhost:8000/api/ingest

# Fetch customers from database
curl http://localhost:8000/api/customers?page=1&limit=5
```

---

##  Sample Response

```json
{
  "data": [
    {
      "customer_id": "C001",
      "first_name": "John",
      "last_name": "Doe",
      "email": "john@example.com"
    }
  ],
  "total": 20,
  "page": 1,
  "limit": 5
}
```

---

##  Project Structure

```
BACKEND-ASSESSMENT/
├── docker-compose.yml
├── README.md
├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt
└── pipeline-service/
    ├── main.py
    ├── models/customer.py
    ├── services/ingestion.py
    ├── database.py
    ├── Dockerfile
    └── requirements.txt
```

---

##  Features

*  Flask-based mock API with JSON data source
*  Pagination support in API responses
*  FastAPI ingestion pipeline with automatic pagination handling
*  Upsert logic (update existing records, insert new ones)
*  PostgreSQL integration using SQLAlchemy
*  Fully Dockerized multi-service architecture
*  Clean and modular project structure

---

##  Notes / Assumptions

* Flask service simulates an external data provider
* FastAPI handles ingestion and exposes processed data
* PostgreSQL is used for persistent storage
* Ensure Docker is running before executing commands

---

##  Author

Shreya Deshpande
