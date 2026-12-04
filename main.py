from fastapi import FastAPI
from database import engine , Base
from models.student import Student
from routes.student_routes import router

Base.metadata.create_all(bind=engine)
app=FastAPI()
app.include_router(router)
@app.get("/")
def home():
    return {"message":"Student Management API"}
