from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "Visualizations"
OUT.mkdir(exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.titleweight": "bold",
    "axes.spines.top": False,
    "axes.spines.right": False,
})
COLORS = {"fy24": "#A8B4C0", "fy25": "#D97706", "accent": "#F59E0B", "dark": "#1F2937"}

def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(fig)

# Revenue, income and profit
labels = ["Revenue", "Total Income", "EBIT", "PAT"]
fy24 = [96420.98, 98281.51, 5640.28, 3335.27]
fy25 = [97894.75, 100365.08, 6533.01, 8004.99]
x = np.arange(len(labels)); w = 0.36
fig, ax = plt.subplots(figsize=(10, 6))
b1 = ax.bar(x-w/2, np.array(fy24)/1000, w, label="FY24", color=COLORS["fy24"])
b2 = ax.bar(x+w/2, np.array(fy25)/1000, w, label="FY25", color=COLORS["fy25"])
ax.set_xticks(x, labels); ax.set_ylabel("₹ Thousand Crores")
ax.set_title("Income Statement Performance: FY24 vs FY25")
ax.legend(frameon=False)
ax.bar_label(b1, fmt="%.1f", padding=3); ax.bar_label(b2, fmt="%.1f", padding=3)
save(fig, "income_statement_comparison.png")

# Balance sheet scale
labels = ["Total Assets", "Total Equity", "LT Borrowings", "ST Borrowings"]
fy24 = [160732, 44186, 43718, 6406]
fy25 = [198136, 56470, 64601, 11635]
x = np.arange(len(labels)); w = 0.36
fig, ax = plt.subplots(figsize=(10, 6))
b1 = ax.bar(x-w/2, np.array(fy24)/1000, w, label="FY24", color=COLORS["fy24"])
b2 = ax.bar(x+w/2, np.array(fy25)/1000, w, label="FY25", color=COLORS["fy25"])
ax.set_xticks(x, labels); ax.set_ylabel("₹ Thousand Crores")
ax.set_title("Balance Sheet Scale: FY24 vs FY25")
ax.legend(frameon=False)
ax.bar_label(b1, fmt="%.0f", padding=3); ax.bar_label(b2, fmt="%.0f", padding=3)
save(fig, "balance_sheet_comparison.png")

# Liquidity
labels = ["Current Ratio", "Quick Ratio", "Cash Ratio"]
fy24 = [0.82, 0.61, 0.09]; fy25 = [0.86, 0.64, 0.11]
x = np.arange(len(labels)); w = 0.36
fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(x-w/2, fy24, w, label="FY24", color=COLORS["fy24"])
ax.bar(x+w/2, fy25, w, label="FY25", color=COLORS["fy25"])
ax.set_xticks(x, labels); ax.set_ylabel("Ratio")
ax.set_title("Liquidity Ratios")
ax.legend(frameon=False)
for i, v in enumerate(fy25): ax.text(i+w/2, v+0.025, f"{v:.2f}", ha="center")
save(fig, "liquidity_ratios.png")

# Coverage
labels = ["DSCR", "ISCR"]
fy24 = [2.54, 3.56]; fy25 = [2.61, 3.41]; benchmark = [1.5, 2.0]
x = np.arange(len(labels)); w = 0.36
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(x-w/2, fy24, w, label="FY24", color=COLORS["fy24"])
ax.bar(x+w/2, fy25, w, label="FY25", color=COLORS["fy25"])
ax.scatter(x+w/2, benchmark, marker="_", s=700, color="#DC2626", linewidth=3, zorder=3, label="Minimum benchmark")
ax.set_xticks(x, labels); ax.set_ylabel("Coverage (times)")
ax.set_title("Debt Service Coverage")
ax.legend(frameon=False)
ax.set_ylim(0, 4.1)
save(fig, "coverage_ratios.png")

# Profitability and returns
labels = ["Operating\nMargin", "Net Profit\nMargin", "ROA", "ROCE", "ROE"]
fy24 = [10.47, 3.39, 2.30, 8.10, 9.10]
fy25 = [13.06, 7.98, 4.42, 12.44, 15.87]
x = np.arange(len(labels)); w = 0.36
fig, ax = plt.subplots(figsize=(10, 6))
b1 = ax.bar(x-w/2, fy24, w, label="FY24", color=COLORS["fy24"])
b2 = ax.bar(x+w/2, fy25, w, label="FY25", color=COLORS["fy25"])
ax.set_xticks(x, labels); ax.set_ylabel("Percent")
ax.set_title("Profitability and Return Metrics")
ax.legend(frameon=False)
ax.bar_label(b1, fmt="%.1f%%", padding=3); ax.bar_label(b2, fmt="%.1f%%", padding=3)
save(fig, "profitability_returns.png")
