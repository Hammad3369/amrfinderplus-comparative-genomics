import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#==============================
# Load data
#==============================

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
class_col = resolve_col('Class')
element_col = resolve_col('Element Symbol')


#=============================
# Build Class Abundance Matrix
#=============================

class_counts = (
    df
    .pivot_table(
        index=strain_col,
        columns=class_col,
        values=element_col,
        aggfunc="count",
        fill_value=0
    )
)

# Save matrix for future use
class_counts.to_excel("figure2_class_abundance_matrix.xlsx")

print(
    f"Class abundance matrix created: "
    f"{class_counts.shape[0]} strains x {class_counts.shape[1]}"
)

# =================
# Remove ultra-rare classess (noise)
# ==================

class_counts = class_counts.loc[:, class_counts.sum() >= 2]


# ====================
# Plot and save to file (non-interactive)
plt.figure(figsize=(12, 8))
ax = sns.heatmap(
    class_counts,
    cmap="viridis",
    linewidths=0.3,
    linecolor="lightgrey",
    cbar_kws={"label": "Element count"}
)
ax.set_xlabel("Class")
ax.set_ylabel("Strain")
ax.set_title("Class-level Abundance of Elements Across Strains")

out_png = "class_abundance_heatmap.png"
plt.tight_layout()
plt.savefig(out_png, dpi=200, bbox_inches="tight")
plt.close()
print(f"Saved class abundance heatmap to '{out_png}'")