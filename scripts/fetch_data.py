import requests
import pandas as pd
import time
import os

BASE_URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"

def fetch_data(start, end):
    params = {
        "format": "geojson",
        "starttime": start,
        "endtime": end,
        "minmagnitude": 4
    }

    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        print(f"Error fetching {start} to {end}: {e}")
        return []

    records = []

    for f in data.get("features", []):
        props = f.get("properties", {})
        geo = f.get("geometry", {})

        coords = geo.get("coordinates", [None, None, None])

        record = {
            "id": f.get("id"),
            "time": props.get("time"),
            "updated": props.get("updated"),
            "mag": props.get("mag"),
            "place": props.get("place"),
            "status": props.get("status"),
            "tsunami": props.get("tsunami"),
            "sig": props.get("sig"),
            "net": props.get("net"),
            "nst": props.get("nst"),
            "dmin": props.get("dmin"),
            "rms": props.get("rms"),
            "gap": props.get("gap"),
            "magType": props.get("magType"),
            "magError": props.get("magError"),
            "depthError": props.get("depthError"),
            "magNst": props.get("magNst"),
            "locationSource": props.get("locationSource"),
            "magSource": props.get("magSource"),
            "types": props.get("types"),
            "ids": props.get("ids"),
            "sources": props.get("sources"),
            "type": props.get("type"),
            "longitude": coords[0],
            "latitude": coords[1],
            "depth_km": coords[2]
        }

        records.append(record)

    return records


# Create data folder if not exists
os.makedirs("data", exist_ok=True)

all_data = []

for year in range(2020, 2026):
    for month in range(1, 13):
        start = f"{year}-{month:02d}-01"
        if month == 12:
            end = f"{year+1}-01-01"
        else:
            end = f"{year}-{month+1:02d}-01"

        print(f"Fetching {start} → {end}")
        all_data.extend(fetch_data(start, end))
        time.sleep(1)

df = pd.DataFrame(all_data)

# Convert timestamps safely
df["time"] = pd.to_datetime(df["time"], unit="ms", errors="coerce")
df["updated"] = pd.to_datetime(df["updated"], unit="ms", errors="coerce")

# Remove duplicates
df.drop_duplicates(subset=["id"], inplace=True)

# Save file
df.to_csv("data/earthquakes_raw.csv", index=False)

print("✅ Data saved to data/earthquakes_raw.csv")