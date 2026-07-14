from sqlalchemy import Column,Integer,String
from database import Base


class Employee(Base):
    __tablename__="employee"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,unique=True,nullable=False)
    age=Column(Integer,nullable=False)
    gender=Column(String,nullable=False)
    department=Column(String,nullable=False)
    role=Column(String,nullable=False)
    salary=Column(Integer,nullable=False)

