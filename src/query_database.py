import sqlite3
import pandas as pd

conn = sqlite3.connect("data/estate_iq.db")

query = """
SELECT City, Date, AVG(HomeValue) AS AverageValue
FROM home_values
WHERE City = 'Frisco'
GROUP BY City, Date
ORDER BY Date DESC
LIMIT 12
"""

results = pd.read_sql_query(query, conn)

print(results.round(2).to_string(index=False))

conn.close()
