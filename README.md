# Automated GST & Vendor Invoice Reconciliation Bot

![Python](https://img.shields.io/badge/Python-3.10+-blue) ![Excel](https://img.shields.io/badge/Output-OpenPyXL%20Audit%20Workbook-green) ![Finance](https://img.shields.io/badge/Domain-GST%20%2F%20Finance%20MIS-informational) ![License](https://img.shields.io/badge/License-MIT-lightgrey)

An automated **Purchase Register vs. GSTR-2B reconciliation bot** that matches vendor invoices by GSTIN and invoice number, flags missing filings and tax amount discrepancies, and exports an audit-ready Excel exception workbook (`output/GST_Reconciliation_Report.xlsx`).

## Key Verified Findings
- **Invoices Reconciled:** **1,500 invoices** cross-checked between internal books and GSTR-2B portal data.
- **Match Rate:** **1,330 exact matches (88.67%)**.
- **Exceptions Identified:** **75 invoices missing in GSTR-2B** and **95 amount mismatches**, isolating **₹661,604.97** in Input Tax Credit (ITC) variance for vendor follow-up.

## Visual Outputs
![GST Reconciliation Status](assets/gst_reconciliation_status.png)
![ITC Variance by Exception](assets/itc_variance_by_exception.png)

## Quick Start
```bash
pip install -r requirements.txt
python src/run_analysis.py
```

---

## Author & Portfolio

**Yash Sharma** — Data Analyst · Business Analyst · MIS & BI Specialist  
📍 Rewari, Haryana, India  
📧 Email: [sharma609406@gmail.com](mailto:sharma609406@gmail.com)  
🌐 Portfolio: [sharma609406-cloud.github.io](https://sharma609406-cloud.github.io)  
💻 GitHub: [github.com/sharma609406-cloud](https://github.com/sharma609406-cloud)
