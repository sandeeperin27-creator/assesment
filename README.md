# Backend Developer Technical Assessment

## Overview

This project implements a containerized data pipeline using:

* Flask for mock customer data API
* FastAPI for data ingestion and querying
* PostgreSQL for data storage
* Docker Compose for orchestration

### Data Flow

```
Flask (JSON API) → FastAPI (Ingestion) → PostgreSQL → API Response
```

---

## Project Structure

```
project-root/
├── docker-compose.yml
├── README.md

├── mock-server/
│   ├── app.py
│   ├── data/customers.json
│   ├── Dockerfile
│   └── requirements.txt

└── pipeline-service/
    ├── main.py
    ├── database.py
    ├── models/customer.py
    ├── services/ingestion.py
    ├── Dockerfile
    └── requirements.txt
```

---

## Prerequisites

* Docker Desktop (running)
* Python 3.10+
* Git

---

## Setup and Run

### 1. Clone the repository

```
git clone <your-repo-url>
cd project-root
```

### 2. Start all services

```
docker-compose up --build
```

### 3. Run in background (optional)

```
docker-compose up -d
```

---

## Testing the Application

### 1. Test Flask API

```
curl "http://localhost:5000/api/customers?page=1&limit=5"
```

### 2. Health Check

```
curl "http://localhost:5000/api/health"
```

### 3. Ingest Data

```
curl -X POST http://localhost:8000/api/ingest
```

### 4. Fetch Customers (FastAPI)

```
curl "http://localhost:8000/api/customers?page=1&limit=5"
```

### 5. Get Single Customer

```
curl http://localhost:8000/api/customers/C001
```

---

## Features Implemented

### Flask Mock Server

* Loads customer data from JSON file
* Pagination support (page, limit)
* Fetch single customer by ID
* Health check endpoint
* Proper 404 handling

### FastAPI Pipeline Service

* Fetches data from Flask API
* Handles pagination automatically
* Inserts and updates data (upsert logic)
* Stores data in PostgreSQL using SQLAlchemy
* Provides:

  * Paginated customer API
  * Single customer API
  * Ingestion endpoint

### PostgreSQL

* Structured customer table
* Primary key: customer_id
* Supports update and insert operations

### Docker Compose

* Multi-container orchestration
* Service-to-service communication
* Environment-based configuration

---

## Database Schema

| Column          | Type           |
| --------------- | -------------- |
| customer_id     | VARCHAR(50) PK |
| first_name      | VARCHAR(100)   |
| last_name       | VARCHAR(100)   |
| email           | VARCHAR(255)   |
| phone           | VARCHAR(20)    |
| address         | TEXT           |
| date_of_birth   | DATE           |
| account_balance | DECIMAL(15,2)  |
| created_at      | TIMESTAMP      |

---

## Error Handling

* 404 for missing customers
* API failure handling during ingestion
* Database rollback on failure
* Input validation for pagination

---

## Key Design Decisions

* Pagination handling ensures scalability
* Upsert logic prevents duplicate data
* Service separation improves modularity
* Dockerized setup ensures portability
* Environment variables used for configuration

---

## Submission Checklist

* [x] All 3 services start with docker-compose up
* [x] Flask serves data with pagination
* [x] FastAPI ingests data successfully
* [x] All API endpoints work

---

## Summary

This project demonstrates a production-style data pipeline where:

* Data is exposed via a REST API using Flask
* Data is ingested and processed using FastAPI
* Data is stored in PostgreSQL
* All services are containerized using Docker Compose

---

## Future Improvements

* Add dlt library for ingestion pipeline
* Implement retry mechanism and logging
* Add authentication
* Use Pydantic schemas for validation
* Add unit and integration tests

---
