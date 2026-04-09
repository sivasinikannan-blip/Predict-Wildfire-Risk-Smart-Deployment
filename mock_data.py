from sqlalchemy.orm import Session
from database import SessionLocal, WeatherData, SatelliteHotspot, FireHistory, Resource, Alert
from datetime import datetime, timedelta, timezone

def seed_data(db: Session):
    if db.query(Alert).count() > 0:
        return # Already seeded

    # Seed Alerts
    alerts = [
        Alert(severity="high", message="Rapidly spreading fire detected in Region A"),
        Alert(severity="medium", message="Dry conditions increasing fire risk in Region B"),
    ]
    db.add_all(alerts)

    # Seed Resources
    resources = [
        Resource(type="truck", status="available", location_lat=34.0522, location_lng=-118.2437),
        Resource(type="truck", status="deployed", location_lat=34.1522, location_lng=-118.1437),
        Resource(type="helicopter", status="available", location_lat=34.0122, location_lng=-118.3437),
        Resource(type="crew", status="available", location_lat=34.0822, location_lng=-118.2037),
    ]
    db.add_all(resources)

    # Seed Weather
    weather = [
        WeatherData(location="Region A", temperature=35.5, humidity=12.0, wind_speed=25.0),
        WeatherData(location="Region B", temperature=30.0, humidity=20.0, wind_speed=15.0),
    ]
    db.add_all(weather)

    # Seed Hotspots (roughly around LA area)
    hotspots = [
        SatelliteHotspot(latitude=34.1022, longitude=-118.2437, confidence=95.0),
        SatelliteHotspot(latitude=34.1222, longitude=-118.2037, confidence=82.0),
        SatelliteHotspot(latitude=34.0822, longitude=-118.3037, confidence=45.0),
    ]
    db.add_all(hotspots)

    db.commit()

if __name__ == "__main__":
    db = SessionLocal()
    seed_data(db)
    db.close()
    print("Database seeded completely.")
