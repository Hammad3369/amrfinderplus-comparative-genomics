import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap


# =======================
# Maintaining the style consistancy
# =======================

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.size": 10,
    "axes.titlesize": 14,
    "axes.labelsize": 11,
    "xtick.labelsize": 7,
    "ytick.labelsize": 8
})
#==================
# Load data
#==================

presence =pd.read_excel(
    "Absence_Presence_matrix.xlsx",
    index_col=0
)

#==================
# Forcing Binary Matrix
#==================

presence = (presence > 0).astype(int)

#===================
# Removing Ultra rare elements
#===================

min_strain_support = 2
presence = presence.loc[:, presence.sum(axis=0) >= min_strain_support]


#====================
# Order the strains (ROWS)
#====================
# By total element count (descending)

strain_order = presence.sum(axis=1).sort_values(ascending=False).index
presence = presence.loc[strain_order]

#=================
# Order elements (columns)
#=================

element_order = presence.sum(axis=0).sort_values(ascending=False).index
presence = presence[element_order]

#====================
# Custom Color Map (Binary)
#====================


binary_cmap = ListedColormap([
    "#F2F2F2",  # absence
    "#1F6E8C",  # presence
])

# ====================
# Adaptive Gridlines
# ====================


if presence.shape[1] > 100:
    lw = 0
else:
    lw = 0.15
    
# ===================
# Plot Heatmap
# ===================

plt.figure(figsize=(16, 10))

ax = sns.heatmap(
    presence,
    cmap=binary_cmap,
    linewidths=lw,
    linecolor="#D9D9D9",
    cbar_kws={"label": "Element Status",
              "ticks":[0, 1]
        }
    
)

#=============
# Semantic ColorBar Labels
#=============

cbar = ax.collections[0].colorbar
cbar.set_ticklabels(["Absent", "Present"])

#==============
# Axis Labels & Title
#==============

ax.set_xlabel("Element Symbol (ordered by prevalence)")
ax.set_ylabel("Strain (ordered by total elements)")

plt.xticks(rotation=90)
plt.yticks(rotation=0)

plt.title(
    "Strain-wise Presence of Resistance Elements\n"
    "Rows ordered by total element count; columns ordered by prevalence",
    pad=14
)

plt.tight_layout()

# =================
# Export Figure
# ==================

png_out = "figure1_presence_heatmap_ordered.png"
pdf_out = "figure1_presence_heat_ordered.pdf"

plt.savefig(png_out, dpi=300, bbox_inches="tight")
plt.savefig(pdf_out, bbox_inches="tight")
plt.close()

print("Publication-grade presence/absence heatmap created:")
print(f"  - PNG: {png_out}")
print(f" - PDF: {pdf_out}")