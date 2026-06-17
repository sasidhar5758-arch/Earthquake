from sqlalchemy import create_engine
import pandas as pd

# Load cleaned data
df = pd.read_csv("data/earthquakes_clean.csv")

# MySQL connection
engine = create_engine("mysql+pymysql://root:12345@localhost/earthquake_db")

# Upload to MySQL
df.to_sql("earthquakes", con=engine, if_exists="replace", index=False)

print("✅ Data loaded into MySQL")