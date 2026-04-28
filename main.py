from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# this allows our reatc app to talk to our python backend
app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000", "http://localhost:3001", "http://localhost:3002"],
    allow_methods = ["*"],
    allow_headers = ["*"],
)

#  our first API endpoint

@app.get("/") 
def home():
    return { "message": "LearnAI Backend is running!"}

# get all coruses
@app.get("/courses")
def get_courses():
    courses = [
        {"id": 1, "title": "Neural Networks from Scratch", "instructor": "Dr. Priya Nair", "hours": 28, "tags": ["machine learning", "deep learning", "python"], "match": 94},
        {"id": 2, "title": "MLOps and Model Deployment", "instructor": "Siddharth Rao", "hours": 22, "tags": ["mlops", "deployment", "python"], "match": 89},
        {"id": 3, "title": "Advanced Python for Data Scientists", "instructor": "Meera Iyer", "hours": 18, "tags": ["python", "data science"], "match": 85},
        {"id": 4, "title": "Applied ML with scikit-learn", "instructor": "Kavya Menon", "hours": 32, "tags": ["machine learning", "python", "scikit-learn"], "match": 80},
        {"id": 5, "title": "SQL for Data Analysis", "instructor": "Rajan Verma", "hours": 14, "tags": ["sql", "data analysis"], "match": 70},
    ]

    return courses 