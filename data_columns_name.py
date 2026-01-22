 


# import pymysql

import pandas as pd
import pymysql
conn = pymysql.connect(host='localhost', user='root', password='xolva123@A', db='xolva')
# cursor = conn.cursor()

# # Get all columns with their types
# cursor.execute("SHOW COLUMNS FROM tbl_ror")
# columns = cursor.fetchall()

# for col in columns:
#     old_name = col[0]
#     col_type = col[1]  # original type
#     new_name = old_name.replace('.', '_')
#     if old_name != new_name:
#         sql = f"ALTER TABLE tbl_ror CHANGE `{old_name}` `{new_name}` {col_type}"
#         print("Running:", sql)  # optional debug
#         cursor.execute(sql)

# conn.commit()
# conn.close()




# Connect and load tables
# conn = pymysql.connect(host='localhost', user='root', password='root123@A', db='xolva')

tbl_ebms = pd.read_sql("SELECT country, university FROM tbl_ebms", conn)
tbl_ror = pd.read_sql("SELECT names_types_ror_display, locations_geonames_details_country_name FROM tbl_ror", conn)

# Merge logic: fuzzy/partial match
merged_rows = []

for _, ebms_row in tbl_ebms.iterrows():
    uni_name = ebms_row['university'].lower()
    country_name = ebms_row['country'].lower()
    
    # Filter rows in tbl_ror where uni_name exists in names_types_ror_display
    # match = tbl_ror[tbl_ror['names_types_ror_display'].str.lower().str.contains(uni_name)]
    match = tbl_ror[tbl_ror['names_types_ror_display'].str.lower().str.contains(uni_name, regex=False)]

    
    # Optional: filter by country also if needed
    match = match[match['locations_geonames_details_country_name'].str.lower() == country_name]
    
    
    if not match.empty:
        for _, ror_row in match.iterrows():
            merged_rows.append({
                'ebms_country': ebms_row['country'],
                'ebms_university': ebms_row['university'],
                'ror_university': ror_row['names_types_ror_display'],
                'ror_country': ror_row['locations_geonames_details_country_name']
            })

merged_df = pd.DataFrame(merged_rows)
print(merged_df)
