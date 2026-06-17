import pandas as pd
import re
import os

file_path = os.path.join("data", "earthquakes_raw.csv")

df = pd.read_csv(file_path)

# Convert datetime
df["time"] = pd.to_datetime(df["time"], errors="coerce")
df["updated"] = pd.to_datetime(df["updated"], errors="coerce")

# Extract country
def extract_country(place):
    if pd.isna(place):
        return "Unknown"
    if "," in place:
        return place.split(",")[-1].strip()
    return "Unknown"

df["country"] = df["place"].apply(extract_country)

# Fill numeric columns
numeric_cols = ["mag", "depth_km", "nst", "dmin", "rms", "gap",
                "magError", "depthError", "magNst", "sig"]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df[col].fillna(df[col].median(), inplace=True)

# Derived columns
df["year"] = df["time"].dt.year
df["month"] = df["time"].dt.month
df["day"] = df["time"].dt.day
df["hour"] = df["time"].dt.hour
df["day_of_week"] = df["time"].dt.day_name()

# Depth category
def depth_category(d):
    if d < 70:
        return "Shallow"
    elif d <= 300:
        return "Intermediate"
    return "Deep"

df["depth_category"] = df["depth_km"].apply(depth_category)

# Magnitude category
def mag_category(m):
    if m < 4:
        return "Minor"
    elif m < 5:
        return "Light"
    elif m < 6:
        return "Moderate"
    elif m < 7:
        return "Strong"
    elif m < 8:
        return "Major"
    return "Great"

df["mag_category"] = df["mag"].apply(mag_category)

# Save cleaned file
df.to_csv("data/earthquakes_clean.csv", index=False)

print("✅ Cleaned data saved")