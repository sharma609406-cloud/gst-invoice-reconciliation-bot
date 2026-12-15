import os, json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from generate_data import generate_gst_ledgers

os.makedirs("assets", exist_ok=True)
os.makedirs("output", exist_ok=True)

books, portal = generate_gst_ledgers()
merged = pd.merge(books, portal, on=["invoice_no", "vendor_gstin"], how="outer")
merged["gst_diff_inr"] = (merged["gst_amount_books"].fillna(0) - merged["gst_amount_2b"].fillna(0)).round(2)

def classify(row):
    if pd.isna(row["gst_amount_2b"]):
        return "Missing in GSTR-2B"
    if pd.isna(row["gst_amount_books"]):
        return "Missing in Books"
    if abs(row["gst_diff_inr"]) <= 1.0:
        return "Exact Match"
    return "Amount Mismatch"

merged["reconciliation_status"] = merged.apply(classify, axis=1)
status_df = merged.groupby("reconciliation_status", as_index=False).agg(
    invoice_count=("invoice_no", "count"),
    itc_variance_inr=("gst_diff_inr", "sum")
).sort_values("invoice_count", ascending=False)

with pd.ExcelWriter("output/GST_Reconciliation_Report.xlsx", engine="openpyxl") as writer:
    status_df.to_excel(writer, sheet_name="Summary", index=False)
    merged[merged["reconciliation_status"] != "Exact Match"].to_excel(writer, sheet_name="Exceptions_To_Follow_Up", index=False)

sns.set_theme(style="whitegrid")
plt.figure(figsize=(8, 5))
sns.barplot(data=status_df, x="reconciliation_status", y="invoice_count", palette="Set2")
plt.title("GST Invoice Reconciliation Status Breakdown", fontsize=13, fontweight="bold")
plt.xlabel("Status")
plt.ylabel("Invoice Count")
plt.tight_layout()
plt.savefig("assets/gst_reconciliation_status.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
exc = status_df[status_df["reconciliation_status"] != "Exact Match"]
sns.barplot(data=exc, x="reconciliation_status", y="itc_variance_inr", palette="Reds_d")
plt.title("Blocked / Disputed ITC Variance by Exception Type (INR)", fontsize=12, fontweight="bold")
plt.xlabel("Exception Type")
plt.ylabel("ITC Variance (INR)")
plt.tight_layout()
plt.savefig("assets/itc_variance_by_exception.png", dpi=150)
plt.close()

summary = {
    "total_invoices_checked": int(len(merged)),
    "exact_match_count": int((merged["reconciliation_status"] == "Exact Match").sum()),
    "match_rate_pct": round(float((merged["reconciliation_status"] == "Exact Match").mean() * 100), 2),
    "missing_in_2b_count": int((merged["reconciliation_status"] == "Missing in GSTR-2B").sum()),
    "mismatch_count": int((merged["reconciliation_status"] == "Amount Mismatch").sum()),
    "total_itc_at_risk_inr": round(float(merged.loc[merged["reconciliation_status"] != "Exact Match", "gst_diff_inr"].sum()), 2)
}
with open("output/gst_summary.json", "w") as f:
    json.dump(summary, f, indent=2)
print("GST_SUMMARY:", json.dumps(summary))
