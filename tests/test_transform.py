import pandas as pd
from src.pipeline.transform import transform

def test_transform():
    df = pd.DataFrame([{"rate": 100}])
    result = transform(df)
    assert "btc_price_usd" in result.columns