from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, HTMLResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import Session 
from pathlib import Path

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

api_router = APIRouter(prefix="/api")

async def get_session():
    async with AsyncSession(engine) as session:
        yield session


@api_router.post("/students", response_model=StudentResponse)
async def create_student(student_request: StudentRequest, session: AsyncSession = Depends(get_session)) -> StudentResponse:
    return await set_students(session, student_request)


app.include_router(api_router)


@app.get("/")
async def serve_index():
    index_path = Path(__file__).parent.parent / "front" / "index.html"
    if index_path.exists():
        return FileResponse(index_path, media_type="text/html")
    return HTMLResponse("<h1>Error: index.html not found</h1>", status_code=404)


front_path = Path(__file__).parent.parent / "front"
if front_path.exists():
    app.mount("/static", StaticFiles(directory=str(front_path)), name="static")
