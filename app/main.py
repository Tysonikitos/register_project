from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session 


from app.database.connection import create_db_and_tables, engine
from app.database.requests import set_students
from app.domain.student import StudentRequest, StudentResponse


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_session():
    with Session(engine) as session:
        yield session


@app.post("/students", response_model=StudentResponse)
async def create_student(student_request: StudentRequest, session: Session = Depends(get_session)) -> StudentResponse:
    return await set_students(session, student_request)
