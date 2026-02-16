from sqlalchemy import ForeignKey, BigInteger, Numeric, String, Boolean, Integer, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column,relationship
from sqlalchemy.ext.asyncio import AsyncAttrs

class Base(AsyncAttrs,DeclarativeBase):
    pass

class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True,autoincrement=True)
    first_name: Mapped[str] = mapped_column(nullable=True, unique=False)
    last_name: Mapped[str] = mapped_column(nullable=True, unique=True)
    # email: Mapped[str] = mapped_column(nullable=True, unique=True)
    # phone_number: Mapped[int] = mapped_column(nullable=True, unique=True)
    # course: Mapped[str] = mapped_column(String(50),nullable=True, unique=False)
    
