
import pandas as pd

# Input CSV file
input_file = "grid_numbers_detail_page_after_1000.csv"   # apni CSV ka naam yahan likho

# Output CSV file
output_file = "cleaned_data.csv"

# CSV read karo
df = pd.read_csv(input_file)

# University column ko string me convert aur spaces remove karo
df["university"] = df["university"].astype(str).str.strip()

# Rows remove jahan university empty, NaN, ya "nan" string ho
df = df[~df["university"].isin(["", "nan", "NaN"])]

# Cleaned CSV save karo
df.to_csv(output_file, index=False)

print("✅ Rows with NULL, empty, or 'nan' university removed successfully")

