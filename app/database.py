# app/database.py
from sqlalchemy import create_engine, Column, Integer, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os
from dotenv import load_dotenv
import urllib.parse

# Load .env from project root
project_root = os.path.dirname(os.path.dirname(__file__))
load_dotenv(os.path.join(project_root, '.env'))

print("\n=== MYSQL CONFIG LOADED ===")
print("HOST :", os.getenv("MYSQL_HOST"))
print("PORT :", os.getenv("MYSQL_PORT"))
print("USER :", os.getenv("MYSQL_USER"))
print("PASS :", "SET" if os.getenv("MYSQL_PASSWORD") else "EMPTY")
print("DB   :", os.getenv("MYSQL_DB"))
print()

host = os.getenv("MYSQL_HOST", "localhost")
port = int(os.getenv("MYSQL_PORT", "3306"))
user = os.getenv("MYSQL_USER", "root")
password = os.getenv("MYSQL_PASSWORD", "")
db = os.getenv("MYSQL_DB", "forecast_db")

# THIS FIXES THE @ IN PASSWORD BUG
encoded_password = urllib.parse.quote_plus(password)
connection_url = f"mysql+pymysql://{user}:{encoded_password}@{host}:{port}/{db}"

print("CONNECTING TO →", connection_url, "\n")

engine = create_engine(connection_url, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Log(Base):
    __tablename__ = "logs"
    id = Column(Integer, primary_key=True, index=True)
    request_time = Column(DateTime, default=datetime.utcnow)
    task = Column(Text, nullable=False)
    output_json = Column(Text, nullable=False)

Base.metadata.create_all(bind=engine)

def log_request(task: str, output_json: str):
    db = SessionLocal()
    try:
        db.add(Log(task=task, output_json=output_json))
        db.commit()
    except Exception as e:
        db.rollback(), print("LOG ERROR:", e)
    finally:
        db.close()