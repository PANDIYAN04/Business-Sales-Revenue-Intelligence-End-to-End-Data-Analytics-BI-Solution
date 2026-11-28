
import pandas as pd
from pathlib import Path

# 1. Load dataset
ROOT = Path(__file__).resolve().parents[2]

RAW_FILE = ROOT / "data/raw/superstore.csv"
CLEAN_FILE = ROOT / "data/processed/superstore_cleaned.csv"

df = pd.read_csv(RAW_FILE, encoding="latin-1")

print("Original Shape:", df.shape)

# 2. Standardize column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace("-", "_")
)

# 3. Handle missing postal codes
print("\nMissing Values:")
print(df.isnull().sum())

df["postal_code"] = df["postal_code"].fillna(0)

# 4. Remove duplicate rows
print("\nDuplicates:", df.duplicated().sum())
df = df.drop_duplicates()

# 5. Convert data types
df["order_date"] = pd.to_datetime(df["order_date"])
df["ship_date"] = pd.to_datetime(df["ship_date"])

for col in ["sales", "profit", "quantity", "discount"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 6. Validate records
print("\nInvalid Sales:", (df["sales"] < 0).sum())
print("Invalid Quantity:", (df["quantity"] <= 0).sum())
print("Invalid Discounts:", (~df["discount"].between(0, 1)).sum())

# 7. Create business columns
df["order_year"] = df["order_date"].dt.year
df["order_month"] = df["order_date"].dt.month

df["shipping_days"] = (
    df["ship_date"] - df["order_date"]
).dt.days

# 8. Final verification
print("\nFinal Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())

# 9. Save cleaned dataset
CLEAN_FILE.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(CLEAN_FILE, index=False)

print("\nCleaned dataset saved successfully!")
