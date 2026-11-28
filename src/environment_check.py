
import sys

import pandas as pd
import numpy as np
import matplotlib
import seaborn as sns
import sqlalchemy
import pymysql

print("=" * 55)
print("BUSINESS SALES & REVENUE INTELLIGENCE")
print("ENVIRONMENT VALIDATION")
print("=" * 55)

print("\nPython Version:", sys.version.split()[0])
print("Pandas Version:", pd.__version__)
print("NumPy Version:", np.__version__)
print("Matplotlib Version:", matplotlib.__version__)
print("Seaborn Version:", sns.__version__)
print("SQLAlchemy Version:", sqlalchemy.__version__)

# Test Pandas
sample_data = {
    "Product": ["Laptop", "Mobile", "Tablet"],
    "Revenue": [50000, 30000, 20000]
}

df = pd.DataFrame(sample_data)

print("\nSample DataFrame:")
print(df)

print("\nTotal Revenue:", df["Revenue"].sum())

print("\nMySQL Connector:")
print("PyMySQL imported successfully!")

print("\n" + "=" * 55)
print("ENVIRONMENT SETUP SUCCESSFUL!")
print("=" * 55)
