import pandas as pd

#==================
# Configuration
#==================

input_excel = "combined_AMRFinderPlus.xlsx"
output_excel = "strain_one_row_summary.xlsx"

aggregation_columns = [
    "Element Symbol",
    "Element name",
    "Scope name",
    "Type",
    "Subtype",
    "Class",
    "Subclass"
]

#======================
# SCRIPT LOGIC
#======================

df = pd.read_excel(input_excel)

# Normalize and resolve column names (case-insensitive, strip whitespace)
col_map = {c.strip().lower(): c for c in df.columns}

# Resolve required columns
required_cols = ["Strain"] + aggregation_columns
resolved_required = []
missing = []
for rc in required_cols:
    key = rc.strip().lower()
    if key in col_map:
        resolved_required.append(col_map[key])
        continue

    # Try simple fallbacks (e.g., 'Scope name' -> 'Scope')
    alt_key = key.replace(' name', '')
    if alt_key in col_map:
        resolved_required.append(col_map[alt_key])
        continue

    missing.append(rc)

if missing:
    raise ValueError(f"Missing required colums: {set(missing)}")

# Use resolved aggregation column names (preserve order)
resolved_agg_cols = []
for c in aggregation_columns:
    k = c.strip().lower()
    if k in col_map:
        resolved_agg_cols.append(col_map[k])
        continue
    alt = k.replace(' name', '')
    if alt in col_map:
        resolved_agg_cols.append(col_map[alt])
        continue
    # fallback: keep original name (will error later if truly missing)
    resolved_agg_cols.append(c)

# Defining the aggregation rule
def unique_join(series):
    values = {
        str(v).strip()
        for v in series.dropna()
        if str(v).strip()
    }

    return "; ".join(sorted(values))

# Building aggregation dictionary
agg_dict = {col: unique_join for col in resolved_agg_cols}

# Aggregate to one row per strain
strain_summary = (
    df
    .groupby(col_map['strain'], as_index=False)
    .agg(agg_dict)
)

# Write output
strain_summary.to_excel(output_excel, index=False)

print(
    f" one-row-per-strain Excel created: "
    f"{len(strain_summary)} strains written to '{output_excel}'"
)
