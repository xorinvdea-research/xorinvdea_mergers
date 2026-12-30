import pandas as pd
import numpy as np

# =====================================================
# CONFIG
# =====================================================

INPUT_FILE = "tr_oth.csv"                     # EBA 'Other Templates' dataset
OUTPUT_MAIN  = "eba_banks_final.csv"          # DEA-ready dataset
OUTPUT_AUDIT = "eba_audit_trail.csv"          # Full audit of matched labels

# =====================================================
# LOAD DATA
# =====================================================

print("Loading EBA data...")
df = pd.read_csv(INPUT_FILE)

# Clean column names
df.columns = [c.strip() for c in df.columns]

# Auto-detect key columns
col_bank   = next(c for c in df.columns if c.lower() in ["lei", "lei_code", "bank"])
col_amount = next(c for c in df.columns if any(k in c.lower() for k in ["amount","value","obs"]))
col_label  = next(c for c in df.columns if "label" in c.lower())
col_period = next(c for c in df.columns if "period" in c.lower())

# Normalize columns
df["Bank"]   = df[col_bank].astype(str).str.strip()
df["Label"]  = df[col_label].astype(str).str.strip()
df["Amount"] = pd.to_numeric(df[col_amount], errors="coerce")
df["Period"] = pd.to_numeric(df[col_period], errors="coerce")

# =====================================================
# SELECT PERIOD
# =====================================================

available = sorted(df["Period"].dropna().unique())
print(f"Available periods in file: {available}")

TARGET_PERIOD = available[-1]    # use latest available
print(f"Using period: {TARGET_PERIOD}")

df_period = df[df["Period"] == TARGET_PERIOD].copy()
print(f"Rows in selected period: {len(df_period):,}")

# =====================================================
# DEFINE LABEL PATTERNS (SAFEST VERSION)
# =====================================================

PATTERNS = {
    # Inputs
    "x1_interest_expense": [
        "interest expense",
        "interest and similar expenses"
    ],
    "x2_admin": [
        "administrative expenses",
        "general and administrative expenses"
    ],
    "x2_depr": [
        "depreciation"
    ],
    "x2_amor": [
        "amortisation",
        "amortization"
    ],
    "x3_assets": [
        "total assets"
    ],

    # Outputs
    "y1_interest_income": [
        "interest income",
        "interest and similar income"
    ],

    # Non-interest income components
    "y2_fee_net": [
        "net fee and commission income"
    ],
    "y2_fee_inc": [
        "fee and commission income"
    ],
    "y2_fee_exp": [
        "fee and commission expense"
    ],

    # Trading income
    "y2_trading": [
        "net trading income",
        "gains or losses on financial assets and liabilities held for trading"
    ],

    # Dividends
    "y2_div": [
        "dividend income"
    ]
}

def match_any(label, patterns):
    """Return True if label contains any pattern (case-insensitive)."""
    L = label.lower()
    return any(p.lower() in L for p in patterns)

# =====================================================
# MATCH LABELS TO VARIABLES
# =====================================================

print("\nMatching labels to variables...")
records = []

for _, row in df_period.iterrows():
    for var, patterns in PATTERNS.items():
        if match_any(row["Label"], patterns):
            records.append({
                "Bank": row["Bank"],
                "Variable": var,
                "Amount": row["Amount"],
                "Label": row["Label"]
            })
            break

# Audit file shows every matched row & variable
audit = pd.DataFrame(records)
audit.to_csv(OUTPUT_AUDIT, index=False)

print(f"Matched {len(audit):,} rows")
print("\nVariable coverage:")
for var in PATTERNS.keys():
    count = (audit["Variable"] == var).sum()
    print(f"  {var:25s}: {count:6,} rows")

# =====================================================
# AGGREGATE BY BANK
# =====================================================

print("\nAggregating to bank level...")
pivot = audit.pivot_table(
    index="Bank",
    columns="Variable",
    values="Amount",
    aggfunc="sum"
).fillna(0)

# Build final variables
pivot["x1"] = pivot.get("x1_interest_expense", 0)
pivot["x2"] = (
    pivot.get("x2_admin", 0) +
    pivot.get("x2_depr", 0) +
    pivot.get("x2_amor", 0)
)
pivot["x3"] = pivot.get("x3_assets", 0)

pivot["y1"] = pivot.get("y1_interest_income", 0)

# Fees: per-bank logic (correct)
pivot["y2_fees"] = pivot.get("y2_fee_net", 0)
mask_no_net = pivot["y2_fees"] == 0
pivot.loc[mask_no_net, "y2_fees"] = (
    pivot.loc[mask_no_net].get("y2_fee_inc", 0) -
    pivot.loc[mask_no_net].get("y2_fee_exp", 0)
)

pivot["y2"] = (
    pivot["y2_fees"] +
    pivot.get("y2_trading", 0) +
    pivot.get("y2_div", 0)
)

# =====================================================
# FEASIBILITY FILTER
# =====================================================

print("\nFiltering banks with invalid values...")
initial_n = len(pivot)

final = pivot[
    (pivot["x1"] > 0) &
    (pivot["x2"] > 0) &
    (pivot["x3"] > 0) &
    (pivot["y1"] > 0) &
    (pivot["y2"] > 0)
][["x1","x2","x3","y1","y2"]].reset_index()

excluded_n = initial_n - len(final)
print(f"Kept {len(final)} banks, excluded {excluded_n} ({excluded_n/initial_n:.1%})")

# =====================================================
# SUMMARY STATISTICS (OPTIONAL BUT USEFUL)
# =====================================================

print("\n" + "="*60)
print("SUMMARY STATISTICS")
print("="*60)
print(final[["x1","x2","x3","y1","y2"]].describe())

margin = (final["y1"] / final["x1"]).median()
cti = ((final["x1"] + final["x2"]) / (final["y1"] + final["y2"])).median()

print(f"\nMedian interest margin (y1/x1): {margin:.2f}")
print(f"Median cost-to-income ratio: {cti:.2f}")
print(f"Banks with positive interest margin: {(final['y1'] > final['x1']).sum()}/{len(final)}")

# =====================================================
# SAVE FINAL DATASET
# =====================================================

final.to_csv(OUTPUT_MAIN, index=False)
print(f"\n✓ Final dataset saved: {OUTPUT_MAIN}")
print(f"✓ Audit trail saved: {OUTPUT_AUDIT}")
print(f"✓ Ready for DEA / InvDEA / XOR-InvDEA analysis")
