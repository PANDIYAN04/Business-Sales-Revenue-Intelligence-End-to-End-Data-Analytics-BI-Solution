
import os
import pandas as pd

from sqlalchemy import create_engine, URL
from dotenv import load_dotenv

# Load database credentials from .env
load_dotenv()

# Create MySQL connection details
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME")
)

# Create database engine
engine = create_engine(connection_url)

try:
    # Test the connection
    with engine.connect() as connection:

        print("MySQL connection successful!")

        # Check the number of records
        query = "SELECT COUNT(*) AS total_records FROM sales"

        result = pd.read_sql(query, connection)

        print("\nDatabase Record Count:")
        print(result)

except Exception as error:
    print("Database connection failed!")
    print("Error:", error)

finally:
    engine.dispose()
