from pydantic import BaseModel

class Employeecreate(BaseModel):
    id:int
    name:str
    age:int
    gender:str
    department:str
    role:str
    salary:int