from fastapi import FastAPI
from app.routers.student_routers import router as student_routers
from app.routers.student_assessment_scores_router import router as assessment_router
from app.routers.assessment_rubric_router import router as assessment_rubric_router
from app.routers.result_router import router as result_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="TFL CoMentor Video Assessment API",
    description="Student Video Assessment and Evaluation System",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(student_routers)
app.include_router(assessment_router)
app.include_router(assessment_rubric_router)
app.include_router(result_router)

@app.get("/")
def home():
    return{
          "message": "Video Assessment API is running"
    }

  