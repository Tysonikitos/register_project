from typing import Optional
from sqlmodel import SQLModel, Field


class StudentBase(SQLModel):
    first_name: str = Field(unique=False)
    last_name: str = Field(unique=False)

class Student(StudentBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)


class StudentRequest(StudentBase):
    pass


class StudentResponse(StudentBase):
    id: int

