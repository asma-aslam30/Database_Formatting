import pandas as pd
import sqlite3

# ---------------- CSV read ----------------
df_csv = pd.read_csv("grid_numbers_detail_page.csv", dtype=str)
df_csv['grid_number'] = df_csv['grid_number'].str.strip().str.lower()

# ---------------- SQLite connection ----------------
conn = sqlite3.connect("main_database.db")
cursor = conn.cursor()

merged_results = []

for index, row in df_csv.iterrows():
    grid_file = row['grid_number']
    grid_db_format = f"grid.{grid_file}".lower()

    # Dot wali column ke liye quotes use karo
    cursor.execute("""
        SELECT * FROM universities WHERE "external_ids.type.grid.preferred" = ?
    """, (grid_db_format,))
    db_row = cursor.fetchone()

    if db_row:
        db_columns = [desc[0] for desc in cursor.description]
        db_data = dict(zip(db_columns, db_row))
        merged_row = {**row.to_dict(), **db_data}
    else:
        merged_row = row.to_dict()

    merged_results.append(merged_row)

# ---------------- Save merged CSV ----------------
df_merged = pd.DataFrame(merged_results)
df_merged.to_csv("grid_database_merged.csv", index=False)
print("Done! Merged CSV saved as grid_database_merged.csv")

conn.close()
