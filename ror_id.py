import pandas as pd
import re
import os

# --- Configuration ---
# Apne CSV file ka naam yahan likhein:
INPUT_FILE_NAME = 'xolva.csv' 
# Output CSV file ka naam jismein naya column save hoga:
OUTPUT_FILE_NAME = 'processed_ror_output.csv' 
# Woh column ka naam jismein ROR link ('related: https://ror.org/...') hai:
LINK_COLUMN_NAME = 'id' 


# --------------------------------------------------------------------------------------

def extract_ror_id(relationship_string):
    """
    Diye gaye string se ROR ID (03vek6s52) ko Regular Expression (regex) use karke extract karta hai.
    """
    # Agar data NULL/NaN hai, toh skip karein
    if pd.isna(relationship_string):
        return None
    
    # ROR link ko dhoondhe: 'https://ror.org/' ke baad aane wali alphanumeric ID
    ror_pattern = r"https://ror\.org/([a-z0-9]+)"
    
    # re.search poore string mein pattern dhoondhta hai
    match = re.search(ror_pattern, str(relationship_string))
    
    if match:
        # Captured group 1 (ID part) return karein
        return match.group(1)
    else:
        return None

# --------------------------------------------------------------------------------------

def process_csv_file(input_file, output_file, link_col):
    if not os.path.exists(input_file):
        print(f"❌ Error: Input file '{input_file}' not found.")
        return

    print(f"🔄 Loading data from '{input_file}'...")
    
    try:
        # CSV file ko load karein (low_memory=False large files ke liye behtar hai)
        df = pd.read_csv(input_file, low_memory=False)
    except Exception as e:
        print(f"❌ Error loading CSV: {e}")
        return

    print(f"⚙️ Extracting ROR IDs from column '{link_col}'...")
    
    # Function ko 'relationships' column par apply karein aur naya column 'ror_id' bana dein
    df['ror_id'] = df[link_col].apply(extract_ror_id)
    
    # Check karein ki kitni IDs extract hui hain
    extracted_count = df['ror_id'].count()
    total_rows = len(df)
    
    print(f"✅ Extraction complete. {extracted_count} out of {total_rows} rows received ROR ID.")
    
    # Naye data ko CSV file mein save karein
    print(f"💾 Saving processed data to '{output_file}'...")
    df.to_csv(output_file, index=False)
    
    print("✨ Success! New column 'ror_id' added to the output file.")

# --- Run the main process ---
process_csv_file(INPUT_FILE_NAME, OUTPUT_FILE_NAME, LINK_COLUMN_NAME)