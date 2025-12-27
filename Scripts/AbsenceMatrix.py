import pandas as pd

# Load the aggregated-per-strain Excel
df = pd.read_excel("strain_one_row_summary.xlsx")

# Normalize column names mapping (case-insensitive)
col_map = {c.strip().lower(): c for c in df.columns}

def resolve_col(name):
    key = name.strip().lower()
    if key in col_map:
        return col_map[key]
    alt = key.replace(' name', '')
    if alt in col_map:
        return col_map[alt]
    raise KeyError(f"Required column '{name}' not found in input file")

strain_col = resolve_col('Strain')
element_col = resolve_col('Element Symbol')

# Prepare long-format rows by splitting aggregated element lists ("; ")
long_df = df[[strain_col, element_col]].copy()

# Ensure strings and handle missing
long_df[element_col] = (
    long_df[element_col]
    .fillna("")
    .astype(str)
    .str.split(";")
)

# Explode into one row per (strain, element)
long_df = long_df.explode(element_col)

# Strip whitespace and drop empty entries
long_df[element_col] = long_df[element_col].astype(str).str.strip()
long_df = long_df[long_df[element_col] != ""]

if long_df.empty:
    # No elements found — create empty DataFrame
    presence_matrix = pd.DataFrame(columns=[])
else:
    # Build presence/absence crosstab
    presence_matrix = pd.crosstab(long_df[strain_col], long_df[element_col])
    # Convert to binary (0/1)
    presence_matrix = (presence_matrix > 0).astype(int)

# Save the matrix
presence_matrix.to_excel("Absence_Presence_matrix.xlsx")

print(
    f"Presence/absence matrix created: "
    f"{presence_matrix.shape[0]} strains x "
    f"{presence_matrix.shape[1]} elements"
)