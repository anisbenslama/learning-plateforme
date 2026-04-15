from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class LessonBase(BaseModel):
    title: str
    content_type: str  # 'text' or 'video'
    content_url: Optional[str] = None
    video_duration: Optional[int] = None
    order: int

class LessonCreate(LessonBase):
    pass

class Lesson(LessonBase):
    id: int
    course_id: int
    
    class Config:
        from_attributes = True

class CourseBase(BaseModel):
    title: str
    description: str
    price: float = 0.0
    is_free: bool = True
    instructor_id: int
    category: str
    thumbnail_url: Optional[str] = None

class CourseCreate(CourseBase):
    pass

class Course(CourseBase):
    id: int
    created_at: datetime
    updated_at: datetime
    lessons: List[Lesson] = []
    
    class Config:
        from_attributes = True

class EnrollmentBase(BaseModel):
    user_id: int
    course_id: int

class EnrollmentCreate(EnrollmentBase):
    pass

class Enrollment(EnrollmentBase):
    id: int
    enrolled_at: datetime
    progress: float
    completed: bool
    
    class Config:
        from_attributes = True
        