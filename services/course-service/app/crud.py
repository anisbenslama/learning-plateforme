from sqlalchemy.orm import Session
from sqlalchemy import or_
from . import models, schemas

# Course CRUD
def get_course(db: Session, course_id: int):
    return db.query(models.Course).filter(models.Course.id == course_id).first()

def get_courses(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Course).offset(skip).limit(limit).all()

def create_course(db: Session, course: schemas.CourseCreate):
    db_course = models.Course(**course.model_dump())
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course

def search_courses(db: Session, query: str):
    return db.query(models.Course).filter(
        or_(
            models.Course.title.ilike(f"%{query}%"),
            models.Course.description.ilike(f"%{query}%")
        )
    ).all()

# Lesson CRUD
def create_lesson(db: Session, lesson: schemas.LessonCreate, course_id: int):
    db_lesson = models.Lesson(**lesson.model_dump(), course_id=course_id)
    db.add(db_lesson)
    db.commit()
    db.refresh(db_lesson)
    return db_lesson

def get_lessons_by_course(db: Session, course_id: int):
    return db.query(models.Lesson).filter(models.Lesson.course_id == course_id).order_by(models.Lesson.order).all()

# Enrollment CRUD
def enroll_user(db: Session, enrollment: schemas.EnrollmentCreate):
    db_enrollment = models.Enrollment(**enrollment.model_dump())
    db.add(db_enrollment)
    db.commit()
    db.refresh(db_enrollment)
    return db_enrollment

def update_progress(db: Session, enrollment_id: int, progress: float):
    db_enrollment = db.query(models.Enrollment).filter(models.Enrollment.id == enrollment_id).first()
    if db_enrollment:
        db_enrollment.progress = progress
        db_enrollment.completed = progress >= 100
        db.commit()
        db.refresh(db_enrollment)
    return db_enrollment
    