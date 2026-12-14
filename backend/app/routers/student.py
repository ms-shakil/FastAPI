
from fastapi import APIRouter ,HTTPException, status

router = APIRouter(
    prefix="/students", #  /students protiti route er age add hobe
    tags=["Students"]
)

from app.schemas import(
    StudentCreate,
    StudentResponse,
    StudentUpdate
)
data ={
    1:{
        "id":1,
        "name":"shakil",
        "email":"mdshakil@gmail.com",
        "age":25,
        "cgpa":3.2,
        "district":"comilla"
    },
    2:{
        "id":2,
        "name":"SamiyaSultana",
        "email":"Samiya@gmail.com",
        "age":25,
        "cgpa":3.2,
        "district":"Noakhali"
    }
}
next_id = 3
@router.post("/", response_model=StudentResponse,
 status_code= status.HTTP_201_CREATED)
def create_student(student:StudentCreate):
    global next_id
    new_student ={
        "id":next_id,
        **student.model_dump()
    }
    data[next_id]= new_student
    next_id +=1
    return new_student


@router.get("/",
        response_model=list[StudentResponse]  )
def get_students():
    return list(data.values())


@router.get("/{student_id}",
            response_model= StudentResponse)
def get_student(student_id:int):
    if student_id not in data:
        raise HTTPException(
            status_code= 404,
            detail="Student not Found"
        )

    return data[student_id]

@router.patch("/{student_id}",
              response_model=StudentResponse)
def update_student(student_id:int,student:StudentUpdate):
    if student_id not in data:
        raise HTTPException(
               status_code=404,
               detail= "Student Not Found"
        )
    update_data = student.model_dump(exclude_unset=True)
    data[student_id].update(update_data)

    return data[student_id]

@router.delete("/{student_id}")
def delete_student(student_id:int):
    if student_id not in data:
        raise HTTPException (
            status_code=404,
            detail= "Student not found"
        )
    del data[student_id]
    return {
        "message":"Student deleted successfully"
    }


