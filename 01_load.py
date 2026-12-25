from getpass import getpass

import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

df = pd.read_csv("data/data_season.csv")

# Tidy column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
df = df.rename(columns={"yeilds": "yield_value", "crops": "crop"})

# "Sandy loam " and "Sandy loam" are the same soil
for col in ["location", "soil_type", "irrigation", "crop", "season"]:
    df[col] = df[col].str.strip().str.capitalize()
df["soil_type"] = df["soil_type"].fillna("Unknown")

# Temperatures above 50 C are treated as errors: blank them, keep the row
df["temperature"] = df["temperature"].mask(df["temperature"] > 50)

url = URL.create(
    "mysql+pymysql",
    username="root",
    password=getpass("MySQL password: "),
    host="localhost",
    database="agri_db",
)
df.to_sql("farm", create_engine(url), if_exists="replace", index=False)
print("Loaded", len(df), "rows into agri_db.farm")