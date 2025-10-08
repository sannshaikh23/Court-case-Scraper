from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.orm import declarative_base, sessionmaker
import os

Base = declarative_base()
SessionLocal = None

class CaseQuery(Base):
    __tablename__ = "case_queries"
    id = Column(Integer, primary_key=True, index=True)
    state = Column(String(100))               # New
    district = Column(String(100))            # New
    case_type = Column(String(100))
    case_number = Column(String(100))
    case_year = Column(String(10))
    parties = Column(String(1000), nullable=True)
    filing_date = Column(String(100), nullable=True)
    status = Column(String(200), nullable=True)
    next_hearing = Column(String(100), nullable=True)
    raw_response = Column(Text, nullable=True)

def init_db(db_path="instance/court_data.db"):
    global SessionLocal
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    engine = create_engine(f"sqlite:///{db_path}", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
