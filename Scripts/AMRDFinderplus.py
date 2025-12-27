import pandas as pd
from pathlib import Path

# =====================
# USER Configuration
# =====================

# Current directory (where the script is run)
input_dir = Path.cwd()

# Output Excel file
output_excel = "combined_AMRFinderPlus.xlsx"

# Ouput Excel file
required_columns = [
    "Element Symbol",
    "Element name",
    "Scope",
    "Type",
    "Subtype",
    "Class",
    "Subclass"    
]

#===================
# Script Logic
#===================

all_data = []

tsv_files = list(input_dir.glob("*.tsv"))
if not tsv_files:
    raise FileNotFoundError("No TSV files found in the current directory.")

for tsv_file in tsv_files:
    
    # Strain name from filename
    strain_name = tsv_file.stem
    
    # Read TSV
    df = pd.read_csv(tsv_file, sep="\t")

    # Normalize column names (strip and keep mapping for case-insensitive matching)
    normalized_map = {col.strip().lower(): col for col in df.columns}

    # Resolve required columns to the actual DataFrame column names
    resolved_cols = []
    missing = []
    for req in required_columns:
        key = req.strip().lower()
        matched = normalized_map.get(key)
        if matched is None:
            missing.append(req)
        else:
            resolved_cols.append(matched)

    if missing:
        raise ValueError(f"File '{tsv_file.name}' is missing columns: {set(missing)}")

    # Keep only required columns (using resolved actual names)
    df_selected = df[resolved_cols].copy()
    
    # Add strain column
    df_selected.insert(0, "Strain", strain_name)
    
    all_data.append(df_selected)   
    
# Merge all data 
final_df = pd.concat(all_data, ignore_index=True)


# Write Excel
final_df.to_excel(output_excel, index=False)

print(f" combined {len(tsv_files)} TSV files into '{output_excel}' ({len(final_df)} rows).")  