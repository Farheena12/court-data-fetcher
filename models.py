from sqlalchemy import create_engine, Column, String, Integer, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

engine = create_engine('sqlite:///database.db')
Base = declarative_base()

class QueryLog(Base):
    __tablename__ = 'logs'
    id = Column(Integer, primary_key=True)
    case_type = Column(String)
    case_number = Column(String)
    year = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow)
    raw_html = Column(Text)

def init_db():
    Base.metadata.create_all(engine)

def log_query(case_type, case_number, year, raw_html):
    Session = sessionmaker(bind=engine)
    session = Session()
    log = QueryLog(case_type=case_type, case_number=case_number, year=year, raw_html=raw_html)
    session.add(log)
    session.commit()
    session.close()
