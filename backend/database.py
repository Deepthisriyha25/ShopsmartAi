
import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
CA_CERT = BASE_DIR / "certs" / "ca.pem"

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "4000")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(
    connection_url,
    connect_args={
        "ssl": {
            "ca": str(CA_CERT)
        }
    },
    pool_pre_ping=True
)

def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT DATABASE()"))
            print("Connected successfully!")
            print("Database:", result.scalar())
    except Exception as e:
        print("Connection failed:", e)

if __name__ == "__main__":
    test_connection()
