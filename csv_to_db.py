import pandas as pd
import sqlite3

# CSV read karo
df = pd.read_csv("xolva.csv", dtype=str)  # string me read karo taake data safe rahe

# SQLite DB create ya connect karo
conn = sqlite3.connect("main_database.db")  # DB file create ho jaayega
cursor = conn.cursor()

# CSV ko table me insert karo (agar table already nahi hai to create hoga)
df.to_sql("universities", conn, if_exists="replace", index=False)

print("CSV successfully imported into SQLite as 'universities' table!")

conn.close()
