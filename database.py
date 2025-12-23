import os
import urllib
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import sys

load_dotenv()

# Đọc các tham số từ .env
user = os.getenv("SQLSERVER_USER")
password = os.getenv("SQLSERVER_PASSWORD")
server = os.getenv("SQLSERVER_SERVER")
database = os.getenv("SQLSERVER_DATABASE")
driver = os.getenv("SQLSERVER_DRIVER")
trust = os.getenv("SQLSERVER_TRUST")

# Xây dựng Connection String cho ODBC
params = urllib.parse.quote_plus(
    f"DRIVER={{{driver}}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    f"UID={user};"
    f"PWD={password};"
    f"TrustServerCertificate={trust};"
)

SQLALCHEMY_DATABASE_URL = f"mssql+pyodbc:///?odbc_connect={params}"

print(SQLALCHEMY_DATABASE_URL)

# Tạo Engine và Session
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()