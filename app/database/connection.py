import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine 
from sqlmodel import SQLModel 

load_dotenv()

DB_URL = os.getenv("DB_URL")
assert DB_URL, "DB_URL не задан в .env файле!!!"

engine = create_async_engine(DB_URL, echo=True)

async def create_db_and_tables():
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)