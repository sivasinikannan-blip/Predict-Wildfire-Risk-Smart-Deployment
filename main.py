from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import init_db, SessionLocal, WeatherData, SatelliteHotspot, FireHistory, Resource, Alert
from mock_data import seed_data
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI(title="WildGuard AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def on_startup():
    init_db()
    db = SessionLocal()
    seed_data(db)
    db.close()

@app.get("/api/predict-risk")
def get_predict_risk():
    return {"risk_score": 85, "level": "High", "trend": "+5% since yesterday"}

@app.post("/api/predict-spread")
def predict_spread():
    return {"message": "Spread prediction mocked", "spread_velocity_kmh": 12.5, "direction": "North-West"}

@app.post("/api/optimize-resources")
def optimize_resources():
    return {
        "status": "success",
        "efficiency_score": 92,
        "suggested_plan": [
            {"resource_id": 1, "action": "Deploy to Region A", "eta_mins": 15},
            {"resource_id": 3, "action": "Deploy to Region B", "eta_mins": 30}
        ]
    }

@app.get("/api/weather")
def get_weather(db: Session = Depends(get_db)):
    weather = db.query(WeatherData).all()
    return weather

@app.get("/api/alerts")
def get_alerts(db: Session = Depends(get_db)):
    alerts = db.query(Alert).all()
    return alerts

@app.get("/api/resources")
def get_resources(db: Session = Depends(get_db)):
    resources = db.query(Resource).all()
    return resources

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
