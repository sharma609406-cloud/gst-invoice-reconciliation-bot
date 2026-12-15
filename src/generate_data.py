import os
import numpy as np
import pandas as pd

def generate_gst_ledgers(seed=808):
    rng = np.random.default_rng(seed)
    n = 1500
    vendors = [f"27AABCU{1000+i}R1Z{i%9}" for i in range(30)]
    inv_ids = [f"INV-2026-{10000+i}" for i in range(n)]
    taxable = np.round(rng.uniform(4500, 125000, size=n), 2)
    gst_rate = rng.choice([0.05, 0.12, 0.18], size=n, p=[0.2, 0.35, 0.45])
    gst_amt = np.round(taxable * gst_rate, 2)

    books = pd.DataFrame({
        "invoice_no": inv_ids,
        "vendor_gstin": rng.choice(vendors, size=n),
        "taxable_value_books": taxable,
        "gst_amount_books": gst_amt
    })

    # Create GSTR-2B portal file with realistic discrepancies (missing, amount mismatch, extra)
    portal = books.copy()
    portal.rename(columns={"taxable_value_books": "taxable_value_2b", "gst_amount_books": "gst_amount_2b"}, inplace=True)
    drop_idx = rng.choice(n, size=75, replace=False)
    mismatch_idx = rng.choice(list(set(range(n)) - set(drop_idx)), size=95, replace=False)
    portal.loc[mismatch_idx, "gst_amount_2b"] = np.round(portal.loc[mismatch_idx, "gst_amount_2b"] * rng.uniform(0.82, 0.96, size=len(mismatch_idx)), 2)
    portal = portal.drop(index=drop_idx).reset_index(drop=True)

    os.makedirs("data", exist_ok=True)
    books.to_csv("data/purchase_register_books.csv", index=False)
    portal.to_csv("data/gstr2b_portal.csv", index=False)
    return books, portal

if __name__ == "__main__":
    b, p = generate_gst_ledgers()
    print(f"Generated {len(b)} purchase register rows and {len(p)} GSTR-2B rows.")
