from fastapi import FastAPI
from sqlalchemy import create_engine, text
import os

app = FastAPI()

DATABASE_URL = "postgresql://postgres:postgres@db:5432/analytics"
engine = create_engine(DATABASE_URL)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/sales")
def get_sales():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT * FROM fact_sales LIMIT 100"))
        rows = [dict(row._mapping) for row in result]
    return rows