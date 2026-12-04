from sqlalchemy.orm import Session
from models.student import Student
from schemas.student import StudentCreate, StudentUpdate 

def create_student(db:Session,student:StudentCreate):
    new_student=Student(
        name=student.name,
        age=student.age,
        email=student.email
    )
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student

def get_students(db:Session):
    return db.query(Student).all()

def get_student(db:Session,student_id:int):
    return db.query(Student).filter(Student.id==student_id).first()


def update_student(db:Session,student_id:int,student:StudentUpdate):
    db_student=get_student(db,student_id)
    if db_student in None:
        return None
    update_data=student.model_dump(exclude_unset=True)
    for key,value in update_data.items():
        setattr(db_student,key,value)
    db.commit()
    db.refresh(db_student)
    return db_student

def delete_student(db:Session,student_id:int):
    db_student=get_student(db,student_id)
    if db_student is None:
        return None
    db.delete(db_student)
    db.commit()
    return db_student

    



