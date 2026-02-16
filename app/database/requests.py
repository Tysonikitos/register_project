from sqlmodel import Session, select
from domain.student import StudentRequest, Student


async def set_students(session: Session, student_request: StudentRequest) -> Student:
       db_student = Student.model_validate(student_request)

       session.add(db_student)
       session.commit()
       session.refresh(db_student)
       return db_student