from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select
from app.domain.student import StudentRequest, Student


async def set_students(session: AsyncSession, student_request: StudentRequest) -> Student:
       db_student = Student.model_validate(student_request)

       session.add(db_student)
       await session.commit()
       await session.refresh(db_student)
       return db_student