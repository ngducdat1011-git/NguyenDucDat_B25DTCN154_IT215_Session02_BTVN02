""" 
1. Phân tích lỗi
-Endpoint hiện tại: GET /student.
-Lỗi 404: Gọi GET /students bị 404 vì trong source code không định nghĩa endpoint /students
-Lỗi tên endpoint: /student không phù hợp với API lấy danh sách sinh viên, nên dùng /students
-Lỗi return students[0]: Chỉ trả về sinh viên đầu tiên, không trả về toàn bộ danh sách theo yêu cầu

2. Sửa lỗi
-Đổi endpoint từ /student thành /students
-Trả về toàn bộ danh sách students
-Đổi tên hàm thành get_students()

"""
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_students():
    return students