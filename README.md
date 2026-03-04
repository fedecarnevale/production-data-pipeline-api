# Hybrid Data Engineering + Backend Project

## Overview
This project demonstrates:
- Batch ETL pipeline
- REST API (FastAPI)
- PostgreSQL integration
- Dockerized environment
- Modular architecture

## Architecture
API <-> PostgreSQL
ETL Pipeline -> Raw -> Transform -> Load -> PostgreSQL

## Run

```bash
docker-compose up --build
```

API available at:
http://localhost:8000/docs

## Future Improvements
- Add Airflow
- Add Kafka streaming
- Add CI/CD
- Add dbt layer