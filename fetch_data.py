"""Download WHO GHO malaria indicators (OData API, no login) into data/who_gho_malaria_raw.csv.

Source: https://ghoapi.azureedge.net/api/<IndicatorCode>  (WHO Global Health Observatory)
Run:    python fetch_data.py
"""
import datetime as dt
import pandas as pd
import requests

BASE = "https://ghoapi.azureedge.net/api"
INDICATORS = {
    "MALARIA_EST_CASES": "Estimated number of malaria cases",
    "MALARIA_EST_DEATHS": "Estimated number of malaria deaths",
    "MALARIA_EST_INCIDENCE": "Estimated malaria incidence (per 1000 population at risk)",
    "MALARIA_EST_MORTALITY": "Estimated malaria mortality rate (per 100 000 population)",
    "MALARIA_ITN_USE": "Population sleeping under an ITN (%)",
    "MALARIA_ITN_COVERAGE": "Population with access to an ITN (%), modelled",
    "MALARIA_IPTP3_COVERAGE": "Pregnant women receiving >=3 doses IPTp (%)",
}

def get(path):
    r = requests.get(f"{BASE}/{path}", timeout=120)
    r.raise_for_status()
    return r.json()["value"]

countries = {c["Code"]: c["Title"] for c in get("DIMENSION/COUNTRY/DimensionValues")}
rows = []
for code, name in INDICATORS.items():
    for x in get(code):
        rows.append({
            "indicator_code": code, "indicator": name,
            "spatial_type": x["SpatialDimType"], "iso3": x["SpatialDim"],
            "country": countries.get(x["SpatialDim"], x["SpatialDim"]),
            "who_region": x["ParentLocationCode"], "year": x["TimeDim"],
            "value": x["NumericValue"], "low": x["Low"], "high": x["High"],
        })
df = pd.DataFrame(rows)
df["access_date"] = dt.date.today().isoformat()
df.to_csv("data/who_gho_malaria_raw.csv", index=False)
print(df.shape, df.indicator_code.nunique(), "indicators")
