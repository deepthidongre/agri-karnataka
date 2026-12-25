import os
from getpass import getpass

import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

url = URL.create("mysql+pymysql", username="root", password=getpass("MySQL password: "),
                 host="localhost", database="agri_db")
df = pd.read_sql("SELECT * FROM farm", create_engine(url))
os.makedirs("charts", exist_ok=True)

def save(data, kind, title, ylabel, filename):
    data.plot(kind=kind, figsize=(12, 5), title=title, ylabel=ylabel)
    plt.tight_layout()
    plt.savefig("charts/" + filename)
    plt.close()

df["yield_per_area"] = df["yield_value"] / df["area"]
save(df.pivot_table(index="crop", columns="irrigation", values="yield_per_area", aggfunc="median"),
     "bar", "Yield per area by irrigation", "Median yield per unit area", "yield_by_irrigation.png")

save(df["crop"].value_counts(), "bar",
     "Records per crop", "Records", "records_per_crop.png")

save(df[df["crop"] == "Coconut"].groupby("year")["area"].sum(), "line",
     "Recorded coconut area by year", "Total area", "coconut_area_by_year.png")

save(df.groupby("location")["rainfall"].mean(), "bar",
     "Average rainfall in records by location", "Rainfall (mm)", "rainfall_by_location.png")

print("4 charts saved in the charts folder")