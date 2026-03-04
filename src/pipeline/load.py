from sqlalchemy import create_engine
import os

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/analytics"

def load(df):
    engine = create_engine(DATABASE_URL)
    df.to_sql("fact_sales", engine, if_exists="append", index=False)