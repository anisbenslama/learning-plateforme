from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import redis
import json

from . import models, schemas, crud
from .database import SessionLocal, engine

# Créer les tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Course Service", version="1.0.0")

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Redis connection
redis_client = redis.Redis(host='redis', port=6379, decode_responses=True)

# Dépendance pour DB
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"service": "Course Service", "status": "running"}

@app.get("/courses/", response_model=List[schemas.Course])
def get_courses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    # Vérifier cache
    cache_key = f"courses:all:{skip}:{limit}"
    cached = redis_client.get(cache_key)
    
    if cached:
        return json.loads(cached)
    
    courses = crud.get_courses(db, skip=skip, limit=limit)
    redis_client.setex(cache_key, 300, json.dumps([c.dict() for c in courses]))
    
    return courses

@app.get("/courses/{course_id}", response_model=schemas.Course)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = crud.get_course(db, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@app.post("/courses/", response_model=schemas.Course)
def create_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    return crud.create_course(db, course)

@app.get("/courses/search/")
def search_courses(q: str, db: Session = Depends(get_db)):
    return crud.search_courses(db, q)
    