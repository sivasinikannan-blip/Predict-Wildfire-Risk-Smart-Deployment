from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, JSON
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime, timezone
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./wildguard.db")

# Added connect_args for SQLite compatibility
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class WeatherData(Base):
    __tablename__ = "weather_data"
    id = Column(Integer, primary_key=True, index=True)
    location = Column(String, index=True)
    temperature = Column(Float)
    humidity = Column(Float)
    wind_speed = Column(Float)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))

class SatelliteHotspot(Base):
    __tablename__ = "satellite_hotspots"
    id = Column(Integer, primary_key=True, index=True)
    latitude = Column(Float)
    longitude = Column(Float)
    confidence = Column(Float) # 0-100
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))

class FireHistory(Base):
    __tablename__ = "fire_history"
    id = Column(Integer, primary_key=True, index=True)
    region = Column(String)
    acres_burned = Column(Float)
    date_started = Column(DateTime)
    date_contained = Column(DateTime, nullable=True)

class Resource(Base):
    __tablename__ = "resources"
    id = Column(Integer, primary_key=True, index=True)
    type = Column(String) # 'truck', 'helicopter', 'crew'
    status = Column(String) # 'available', 'deployed', 'maintenance'
    location_lat = Column(Float)
    location_lng = Column(Float)

class Alert(Base):
    __tablename__ = "alerts"
    id = Column(Integer, primary_key=True, index=True)
    severity = Column(String) # 'high', 'medium', 'low'
    message = Column(String)
    timestamp = Column(DateTime, default=lambda: datetime.now(timezone.utc))

def init_db():
    Base.metadata.create_all(bind=engine)
