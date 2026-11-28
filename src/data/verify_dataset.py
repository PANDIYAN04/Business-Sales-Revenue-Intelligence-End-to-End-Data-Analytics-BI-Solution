
from pathlib import Path
import pandas as pd

# Locate project directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Dataset location
DATASET_PATH = PROJECT_ROOT / "data" / "raw" / "superstore.csv"

print("=" * 55)
print("SUPERSTORE DATASET VALIDATION")
print("=" * 55)

# Check whether dataset exists
if not DATASET_PATH.exists():
    print("ERROR: Dataset not found!")
    print("Expected location:", DATASET_PATH)
    raise SystemExit(1)

print("\nDataset found successfully!")

# Load dataset
df = pd.read_csv(
    DATASET_PATH,
    encoding="latin-1",
    low_memory=False
)

# Display basic information
print("\nDataset Shape:", df.shape)
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("\nColumn Names:")
for column in df.columns:
    print("-", column)

print("\nFirst 5 Records:")
print(df.head())

# Basic validation
print("\nValidation Results:")

if df.shape == (9994, 21):
    print("PASS: Expected 9,994 rows and 21 columns.")
else:
    print("WARNING: Dataset dimensions differ from expected.")
    print("Expected: 9994 rows, 21 columns")
    print("Received:", df.shape)

print("\nDataset Size:")
print(round(DATASET_PATH.stat().st_size / 1024, 2), "KB")

print("\n" + "=" * 55)
print("DATASET VALIDATION COMPLETED")
print("=" * 55)
