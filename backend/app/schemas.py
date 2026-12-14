from pydantic import BaseModel , EmailStr ,Field

  # This clas used for create student
class StudentCreate( BaseModel):
    name: str =Field(min_length=3, max_length=50)
    email: EmailStr
    age: int =Field(ge=18,le=50)
    cgpa: float = Field(ge=0,le=4)
    district: str
 # This class used for update student
class StudentUpdate(BaseModel) :
    name: str | None = Field(default=None,  min_length=3 , max_length=50)   
    email: EmailStr | None =None
    age: int | None = Field(default=None, ge=18 ,le=50)
    cgpa: float |None = Field  ( default=None,ge=0,le=5)
    district: str | None = None

 # Response student
class StudentResponse (BaseModel):
    id:int
    name:str
    email: EmailStr
    age:int
    cgpa:float
    district:str