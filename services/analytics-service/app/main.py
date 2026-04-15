from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal, engine
from . import models
from datetime import datetime, timedelta

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Analytics Service", version="1.0.0")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"service": "Analytics Service", "status": "running"}

@app.get("/analytics/dashboard")
def get_dashboard_stats(db: Session = Depends(get_db)):
    # Get stats from last 30 days
    thirty_days_ago = datetime.utcnow() - timedelta(days=30)
    
    return {
        "total_courses": 0,
        "total_users": 0,
        "total_enrollments": 0,
        "completion_rate": 0,
        "trends": {
            "daily_enrollments": [],
            "popular_courses": []
        }
    }
    