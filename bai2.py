from fastapi import FastAPI
app = FastAPI()
# Endpoint hiện tại là GET /student.
# Vì chương trình chỉ khai báo route /student nên /students không tồn tại.
# Vì /student biểu thị một sinh viên, còn lấy danh sách phải dùng /students.
# Vì nó chỉ trả về sinh viên đầu tiên thay vì toàn bộ danh sách sinh viên.
# API đúng là GET /students.
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]
@app.get("/students")
def get_students():
    return students