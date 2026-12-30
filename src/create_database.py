import sqlite3
import pandas as pd

home_values = pd.read_csv(
    "data/dfw_home_values.csv",
    dtype={"ZipCode": str}
)

market_growth = pd.read_csv("data/market_growth.csv")

conn = sqlite3.connect("data/estate_iq.db")

home_values.to_sql(
    "home_values",
    conn,
    if_exists="replace",
    index=False
)

market_growth.to_sql(
    "market_growth",
    conn,
    if_exists="replace",
    index=False
)

conn.execute("""
    CREATE INDEX IF NOT EXISTS idx_city_date
    ON home_values (City, Date)
""")

conn.commit()

print("Database created successfully!")
print("Home value records:", len(home_values))
print("Market growth records:", len(market_growth))

conn.close()
