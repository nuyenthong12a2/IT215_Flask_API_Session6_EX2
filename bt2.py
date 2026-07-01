from fastapi import FastAPI ,HTTPException,Query,status 
from pydantic import BaseModel,Field,EmailStr 
from typing import Optional 

app = FastAPI(title ="Quản lý học viên")
students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18},
    {"id":4,"code":"N25DTCN140","name":"Nguyễn Văn Thông","email":"nguyenthong12122015@gmail.com","age":19}
]
class StudentCreate(BaseModel):
    code : str = Field(...,min_length=1,description="Mã học viên không được rỗng")
    name:str =Field(...,min_length=1,description="Tên học viên không được để rỗng")
    email:EmailStr = Field(...,description="Email phải đúng định dạng và không được rỗng")
    age:int=Field(...,gt=0,description="Tuổi phải lớn 0")
class StudentUpdate(BaseModel):
    code:Optional[str] = Field(None,min_length=1)
    name:Optional[str] = Field(None,min_length=1)
    email:Optional[EmailStr]=Field(None)
    age:Optional[int] = Field(None,gt=0)

@app.get("/students",status_code=status.HTTP_200_OK)
def get_students(
    keyword:Optional[str] = Query(None,description="Tìm theo name,code hoặc email"),
    min_age : Optional[int]=Query(None,gt=0,description="Tuổi tối thiểu"),
    max_age : Optional[int]= Query(None,gt=0,description="Tuổi tối đa")
):
    filtered_students = students.copy()
    if keyword:
        keyword_lower = keyword.lower()
        
        filtered_students = [ 
        s for s in filtered_students
        if keyword_lower in s["name"].lower()
        or keyword_lower in s["code"].lower()
        or keyword_lower in s["email"].lower()                       
    ]
        if min_age is not None: 
            filtered_students = [s for s in filtered_students if s["age"]>=min_age]
            
            if max_age is not None:
                filtered_students = [s for s in filtered_students if s["age"]<=max_age]
                return filtered_students
@app.get("/students/{student_id}",status_code=status.HTTP_200_OK)
def get_student(student_id:int):
    for student in students: 
        if student["id"] == student_id:
            return student 
        raise HTTPException (status_code =404,detail="Student not found")

@app.get("/students/{student_id}",status_code=status.HTTP_200_OK)
def get_student(student_id:int):
    for student in students: 
        if student["id"] == student_id: 
            return student 
        raise HTTPException (status_code=404,detail="Student not found")
@app.post("/students",status_code=status.HTTP_201_CREATED)
def create_student(student_data:StudentCreate):
    for student in students: 
        if student["code"].upper() == student_data.code.upper():
            raise HTTPException(
                status_code =status.HTTP_400_BAD_REQUEST,
                detail=f"Student code '{student_data.code}'already exists."
            )
            new_id = max([s["id"] for s in students]+1 if students else 1)
            new_student = {
                "id":new_id,
                "code":student_data.code,
                "name":student_data.name,
                "email":student_data.email,
                "age":student_data.age 
                }
            students.append(new_student)
            return new_student
@app.put("/student/{student_id}",status_code=status.HTTP_200_OK)
def update_student(student_id:int,student_data:StudentUpdate):
    target_student = None
    for student in students:
        if student["id"] == student_id:
            target_student = student 
            break 
        if not target_student:
            raise HTTPException(status_code =404,detail="Student not found")
        if student_data.code:
            for student in students:
                if student["id"] !=student_id and student["code"].upper() == student_data.code.upper():
                    raise HTTPException (
                        status_code = status.HTTP_400_BAD_REQUEST,
                        detail = f"Student code '{student_data.code}'already exists."
                    )
                    target_student["code"] = student_data.code 
                    
                    if student_data.name is not None: 
                        target_student["name"] = student_data.name 
                    if student_data.email is not None: 
                        target_student["email"] = student_data.email
                    if student_data.age is not None: 
                        target_student["age"] = student_data.age 
                        return target_student 

@app.delete("/students/{student_id}",status_code=status.HTTP_200_OK)
def delete_student(student_id:int):
    for index,student in enumerate(students):
        if student["id"] == student_id:
            deleted_student = students.pop(index)
            return{
                "message":"Deleted successfuly ",
                "student":deleted_student
            }     
            raise HTTPException(status_code=404,detail="Status not found")
                   