from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI()

# Dữ liệu mẫu
courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]


# Request Body (để ôn tập Pydantic)
class Course(BaseModel):
    name: str
    category: str
    price: int
    mode: str


# API 1: Lấy danh sách khóa học
@app.get("/courses")
def get_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }


# API 2: Lọc khóa học bằng Query Parameters
@app.get("/courses/search")
def search_courses(
    mode: str | None = Query(default=None),
    category: str | None = Query(default=None)
):
    result = courses

    if mode:
        result = [course for course in result if course["mode"] == mode]

    if category:
        result = [course for course in result if course["category"] == category]

    return {
        "message": "Lọc khóa học thành công",
        "data": result
    }


# API 3: Lấy chi tiết khóa học theo ID
@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course
            }

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy khóa học"
    )


# API mở rộng: Thêm khóa học mới (Request Body)
@app.post("/courses")
def create_course(course: Course):
    new_course = {
        "id": len(courses) + 1,
        **course.model_dump()
    }

    courses.append(new_course)

    return {
        "message": "Thêm khóa học thành công",
        "data": new_course
    }