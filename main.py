import os
import urllib
from datetime import datetime
from typing import List, Optional

from dotenv import load_dotenv
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

# --- 1. CẤU HÌNH DATABASE ---
load_dotenv()

def get_connection_string():
    user = os.getenv("SQLSERVER_USER")
    password = os.getenv("SQLSERVER_PASSWORD")
    server = os.getenv("SQLSERVER_SERVER")
    database = os.getenv("SQLSERVER_DATABASE")
    driver = os.getenv("SQLSERVER_DRIVER")
    trust = os.getenv("SQLSERVER_TRUST")

    # Xây dựng connection string cho ODBC
    conn_str = (
        f"DRIVER={{{driver}}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"UID={user};"
        f"PWD={password};"
        f"TrustServerCertificate={trust};"
    )
    # Encode chuỗi để SQLAlchemy xử lý được
    return f"mssql+pyodbc:///?odbc_connect={urllib.parse.quote_plus(conn_str)}"

engine = create_engine(get_connection_string())
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# --- 2. MODEL DATABASE ---
class NlttMtmn(Base):
    __tablename__ = "nltt_mtmn"
    # SQLAlchemy yêu cầu ít nhất 1 Primary Key để thực hiện CRUD
    name = Column(String(255), primary_key=True, index=True)
    value = Column(Float)
    time = Column(DateTime, default=datetime.utcnow)

# Tạo bảng nếu chưa tồn tại (nếu bảng đã có sẵn thì lệnh này sẽ bỏ qua)
# Base.metadata.create_all(bind=engine)

# --- 3. PYDANTIC SCHEMAS (Validate dữ liệu API) ---
class MtmnSchema(BaseModel):
    name: str
    value: Optional[float] = None
    time: Optional[datetime] = None

    class Config:
        from_attributes = True

# --- 4. FASTAPI APP & DEPENDENCY ---
app = FastAPI(title="NLTT MTMN CRUD API", description="API quản lý dữ liệu SQL Server")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- 5. CÁC ENDPOINT CRUD ---

@app.post("/items/", response_model=MtmnSchema, tags=["CRUD"])
def create_item(item: MtmnSchema, db: Session = Depends(get_db)):
    db_item = NlttMtmn(name=item.name, value=item.value, time=item.time or datetime.now())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@app.get("/items/", response_model=List[MtmnSchema], tags=["CRUD"])
def read_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(NlttMtmn).offset(skip).limit(limit).all()

@app.get("/items/{name}", response_model=MtmnSchema, tags=["CRUD"])
def read_item(name: str, db: Session = Depends(get_db)):
    item = db.query(NlttMtmn).filter(NlttMtmn.name == name).first()
    if not item:
        raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
    return item

@app.put("/items/{name}", response_model=MtmnSchema, tags=["CRUD"])
def update_item(name: str, item_data: MtmnSchema, db: Session = Depends(get_db)):
    db_item = db.query(NlttMtmn).filter(NlttMtmn.name == name).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
    
    db_item.value = item_data.value
    db_item.time = item_data.time or datetime.now()
    db.commit()
    db.refresh(db_item)
    return db_item

@app.delete("/items/{name}", tags=["CRUD"])
def delete_item(name: str, db: Session = Depends(get_db)):
    db_item = db.query(NlttMtmn).filter(NlttMtmn.name == name).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Không tìm thấy bản ghi")
    
    db.delete(db_item)
    db.commit()
    return {"message": f"Đã xóa thành công bản ghi '{name}'"}

# Chạy Server
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)