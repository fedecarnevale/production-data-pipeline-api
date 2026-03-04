import pandas as pd
from datetime import datetime

def transform(df: pd.DataFrame) -> pd.DataFrame:
    df["timestamp"] = datetime.utcnow()
    df.rename(columns={"rate": "btc_price_usd"}, inplace=True)
    return df