import requests
import pandas as pd

def extract():
    url = "https://api.coindesk.com/v1/bpi/currentprice.json"
    response = requests.get(url)
    data = response.json()
    df = pd.DataFrame([{
        "currency": "USD",
        "rate": data["bpi"]["USD"]["rate_float"]
    }])
    return df