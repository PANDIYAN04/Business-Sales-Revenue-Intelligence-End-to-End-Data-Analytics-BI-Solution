
import os
import pandas as pd

from sqlalchemy import create_engine, URL
from dotenv import load_dotenv

# Load database credentials
load_dotenv()

# Create MySQL connection
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

try:
    # Load complete sales table into Pandas
    query = "SELECT * FROM sales"

    df = pd.read_sql(query, engine)

    print("\nDATA LOADED SUCCESSFULLY!")

    # Display dataset shape
    print("\nDataset Shape:")
    print(df.shape)

    # Display first five records
    print("\nFirst Five Records:")
    print(df.head())

    # Display column information
    print("\nDataset Information:")
    df.info()

    # Display statistical summary
    print("\nStatistical Summary:")
    print(df.describe())

except Exception as error:
    print("Error loading data:", error)

finally:
    engine.dispose()
