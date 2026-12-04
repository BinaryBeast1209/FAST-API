from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas.student import (StudentCreate,StudentUpdate,StudentResponse)
from controllers import student_controller


router=APIRouter(prefix="/students",tags=["Students"])


@router.post("/",response_model=StudentResponse)
def create_student(student:StudentCreate,db:Session=Depends(get_db)):
    return student_controller.create_student(db,student)

@router.get("/",response_model=list[StudentResponse])
def get_students(db:Session=Depends(get_db)):
    return student_controller.get_students(db)

@router.get("/{student_id}",response_model=StudentResponse)
def get_student(student_id:int,db:Session=Depends(get_db)):
    student=student_controller.get_student(db,student_id)
    if student is None:
        raise HTTPException(status_code=404,detail="Student Not Found")
    return student

@router.patch("/{student_id}",response_model=StudentResponse)
def update_student(student_id:int,student:StudentUpdate,db:Session=Depends(get_db)):
    updated_student=student_controller.update_student(db,student_id,student)
    if updated_student is None:
        raise HTTPException(status_code=404,detail="Student Not Found")
    return update_student



@router.delete("/{student_id}")
def delete_student(student_id:int,db:Session=Depends(get_db)):
    deleted_student=student_controller.delete_student(db,student_id)
    if delete_student is None:
        raise HTTPException(status_code=404,detail="Student Not Found")
    return {"message":"Student was deleted successfully"}
