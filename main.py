from fastapi import FastAPI
app = FastAPI()

students = [
    {"id": 1, "name": "An", "age": 20, "status": "active"},
    {"id": 2, "name": "Binh", "age": 21, "status": "inactive"},
    {"id": 3, "name": "Cuong", "age": 19, "status": "active"}
]

@app.get("/students")
def get_students():
    return {
        "message": "Danh sách sinh viên",
        "data": students
    }

@app.get("/students/detail")
def get_detail_student():
    return {
        "message": "Chi tiết sinh viên",
        "data": students[0]
    }

@app.post("/students")
def add_student():
    new_student = {
        "id": 4,
        "name": "Nguyen",
        "age": 36,
        "status": "active"
    }
    students.append(new_student)

    return{
        "message": "Da them sinh vien thanh cong",
        "data": students
    }

@app.put("/students/update")
def update_student():
    students[0]["name"] = "Anh Tuan"

    return{
        "message": "Cập nhật sinh viên thành công",
        "data": students[0]
    }

@app.delete("/students/delete")
def delete_student():
    deleted_student = students.pop()

    return {
        "message": "Xóa sinh viên thành công",
        "data": deleted_student
    }

@app.get("/students/statistics")
def student_statistics():
    return {
        "message": "Thống kê sinh viên",
        "total_students": len(students)
    }

@app.get("/students/active")
def active_students():
    active = []

    for student in students:
        if student["status"] == "active":
            active.append(student)

    return {
        "message": "Danh sách sinh viên đang học",
        "data": active
    }

@app.get("/students/top")
def top_students():
    return {
        "message": "Sinh viên tiêu biểu",
        "data": students[0]
    }