from sqlalchemy import Column, Integer, String
from .database import Base

class Person(Base):
    __tablename__ = "people"

    id = Column(Integer, primary_key=True, index=True)

    first_name = Column(String, index=True)
    last_name = Column(String, index=True)

    email = Column(String, unique=True, nullable=True, index=True)
    phone_number = Column(String, nullable=True)

    age = Column(Integer, nullable=True)
    occupation = Column(String, nullable=True)
