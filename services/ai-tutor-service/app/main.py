from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import redis
import json
import os

app = FastAPI(title="AI Tutor Service", version="1.0.0")

# Redis connection
redis_client = redis.Redis(host='redis', port=6379, decode_responses=True)

class Question(BaseModel):
    question: str
    course_id: int
    context: Optional[str] = None

class QuizRequest(BaseModel):
    course_id: int
    num_questions: int = 5
    difficulty: str = "medium"

@app.get("/")
def read_root():
    return {"service": "AI Tutor Service", "status": "running"}

@app.post("/ai-tutor/ask")
async def ask_question(question: Question):
    # Check cache
    cache_key = f"qa:{question.course_id}:{hash(question.question)}"
    cached = redis_client.get(cache_key)
    
    if cached:
        return json.loads(cached)
    
    # Simulate AI response (to be replaced with actual LLM)
    response = {
        "answer": f"Je comprends votre question sur '{question.question}'. Basé sur le contenu du cours, voici la réponse...",
        "confidence": 0.85,
        "related_lessons": [1, 2, 3]
    }
    
    # Cache for 1 hour
    redis_client.setex(cache_key, 3600, json.dumps(response))
    
    return response

@app.post("/ai-tutor/generate-quiz")
async def generate_quiz(quiz_request: QuizRequest):
    cache_key = f"quiz:{quiz_request.course_id}:{quiz_request.num_questions}"
    cached = redis_client.get(cache_key)
    
    if cached:
        return json.loads(cached)
    
    # Generate mock quiz
    quiz = {
        "title": f"Quiz - Course {quiz_request.course_id}",
        "questions": [
            {
                "id": i,
                "text": f"Question {i+1} sur le cours?",
                "options": ["Option A", "Option B", "Option C", "Option D"],
                "correct_answer": 0
            }
            for i in range(quiz_request.num_questions)
        ]
    }
    
    redis_client.setex(cache_key, 3600, json.dumps(quiz))
    return quiz

@app.post("/ai-tutor/recommendations")
async def get_recommendations(user_id: int):
    cache_key = f"recommendations:{user_id}"
    cached = redis_client.get(cache_key)
    
    if cached:
        return json.loads(cached)
    
    recommendations = {
        "recommended_courses": [1, 2, 3],
        "based_on": "user_activity",
        "personalized_message": "Ces cours sont recommandés basés sur votre progression"
    }
    
    redis_client.setex(cache_key, 86400, json.dumps(recommendations))
    return recommendations
    