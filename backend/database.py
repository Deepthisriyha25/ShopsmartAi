
import os
import ssl
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
CA_CERT = BASE_DIR / "certs" / "ca.pem"


def get_setting(name, default=None):
    try:
        value = st.secrets.get(name)
        if value is not None:
            return value
    except Exception:
        pass

    return os.getenv(name, default)


# Database credentials
DB_HOST = get_setting("DB_HOST")
DB_USER = get_setting("DB_USER")
DB_PASSWORD = get_setting("DB_PASSWORD")
DB_NAME = get_setting("DB_NAME")
DB_PORT = int(get_setting("DB_PORT", "4000"))

# SSL certificate: Streamlit Secrets first, local file second
CA_CERT_CONTENT = get_setting("TIDB_CA_CERT")

if CA_CERT_CONTENT:
    ssl_config = ssl.create_default_context(cadata=CA_CERT_CONTENT)
elif CA_CERT.exists():
    ssl_config = {"ca": str(CA_CERT)}
else:
    raise FileNotFoundError("TiDB SSL certificate not found.")

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

engine = create_engine(
    connection_url,
    connect_args={"ssl": ssl_config},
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
