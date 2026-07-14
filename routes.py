from fastapi import APIRouter,Depends,HTTPException
from schemas import Employeecreate
from database import Base,engine,get_db
from models import Employee
from sqlalchemy.orm import Session,sessionmaker,declarative_base
from sqlalchemy import func

apiproject=APIRouter()

# ADD Employee
@apiproject.post("/addEmployee")
def addemployee(data:Employeecreate,db:Session=Depends(get_db)):
    """
    Here These function api route is made for adding employee in database

    for that purpose post RestApi is Created according our model we need to add employee details

    __tablename__="employee"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,unique=True,nullable=False)
    age=Column(Integer,nullable=False)
    gender=Column(String,nullable=False)
    department=Column(String,nullable=False)
    role=Column(String,nullable=False)
    salary=Column(Integer,nullable=False)
    
    """
    entry=Employee(
        id=data.id,
        name=data.name,
        age=data.age,
        gender=data.gender,
        department=data.department,
        role=data.role,
        salary=data.salary
    )
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return{
       "status": "success", 
       "message": "Employee Added successfully", 
       "data": entry
    }

# Show All Employee
@apiproject.get("/allEmployee")
def show_allEmployee(db:Session=Depends(get_db)):
    """
    These routes or restapi is made for fetching all employee from our addbase
    that purpose get method is use



    """
    entry=db.query(Employee).all()
    return{
        "status": "success", 
       "message": " Theae are the all Employee ", 
        "Total":len(entry),
        "Data":entry
    }

# find By Id Employee
@apiproject.get("/allEmployee/{id}")
def findbyid(id:int,db:Session=Depends(get_db)):
    """
    here these routes is made for finding by employee in by their unique identifier 
    we need to specify its id in query parameter /allEmployee/{id} and here get method is use
    
    """
    entry=db.query(Employee).filter(Employee.id==id).first()
    if not entry:
        raise HTTPException(
            Status_code = 404,
            detail="User Not Found",
            status="Error",
            message="Employee not found"
        )
        
    return f"These is employee with his id {id}",entry

# update  employee
@apiproject.put("/allEmployee/{id}")
def findbyidupdate(id:int,data:Employeecreate,db:Session=Depends(get_db)):
    """
     here these routes is made for update employee by thier id 
     for that purpose put method is use
     here id is take by using query parameter /allEmployee/{id}



    """
    entry=db.query(Employee).filter(Employee.id==id).first()
    if not entry:
        raise HTTPException(
            Status_code = 404,
            detail="User Not Found",
            status="Error",
            message="Employee not found"
        )
  
    entry.name=data.name
    entry.age=data.age
    entry.gender=data.gender
    entry.department=data.department
    entry.role=data.role
    entry.salary=data.salary
    
    db.commit()
    return{
        "status": "success", 
       "message": "Employee Update successfully", 
        "Data":entry
    }

#apiproject.delete
@apiproject.delete("/allEmployee/{id}")
def empdelete(id:int,db:Session=Depends(get_db)):
    """
    here these fastapi routes made for delete employee by thier id 
    here delete method is use
    here also we need to specify employee id in thier quey parameter
    """
    entry=db.query(Employee).filter(Employee.id==id).first()
    if not entry:
        raise HTTPException(
            Status_code = 404,
            detail="User Not Found"
        )
    db.delete(entry)
    db.commit()
    return{
        "Status":"Success",
        "message":"Deleted Employee Successfully"
    }

# Search
@apiproject.get("/Search")
def serach_dep_sal(department:str,min_salary:int,db:Session=Depends(get_db)):
    """
    these routes is maded for finding employee by their department and whoose salary greater than salary mention in query parameter
    """
    emp=db.query(Employee).filter(Employee.department==department,Employee.salary>=min_salary).all()
    
    return {
        "Status":"Success",
        "message":"Employee With Deartment and salary greater than min ",
        "data":emp

    }

@apiproject.get("/Search")
def search_dep_sal(department:str,db:Session=Depends(get_db)):
    """
    these routes is maded for fetching employee in respective department whoose having max salary 
    """
    emp=db.query(func.max(Employee.salary)).filter(Employee.department==department).scalar()
    return emp