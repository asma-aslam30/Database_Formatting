import pandas as pd
import glob

# 1. Folder path jahan CSV files hain
path = "csv_files/*.csv"   # folder name change kar lena

# 2. Saari CSV files load karo
all_files = glob.glob(path)

df_list = []

for file in all_files:
    df = pd.read_csv(file)

    # 3. Completely null rows remove
    df = df.dropna(how="all")

    df_list.append(df)

# 4. Merge all CSV data
final_df = pd.concat(df_list, ignore_index=True)

# 5. Save merged CSV
final_df.to_csv("merged_output.csv", index=False)

print("✅ CSV files merged & null rows removed!")
