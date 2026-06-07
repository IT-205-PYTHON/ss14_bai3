# # (1) Phân tích và thiết kế giải pháp
# Hàm `display_students(student_list)` nhận vào danh sách học viên kiểu list và không cần trả về giá trị. Nhiệm vụ của hàm là hiển thị toàn bộ thông tin học viên ra màn hình hoặc thông báo danh sách trống nếu không có dữ liệu.
# Hàm `validate_score(score_input)` nhận vào dữ liệu điểm do người dùng nhập dưới dạng chuỗi. Hàm kiểm tra xem dữ liệu có phải là số và nằm trong khoảng từ 0 đến 10 hay không. Nếu hợp lệ trả về `True`, ngược lại trả về `False`.
# Hàm `find_student_by_id(student_list, student_id)` nhận vào danh sách học viên và mã học viên cần tìm. Hàm duyệt danh sách và trả về vị trí index của học viên nếu tìm thấy, ngược lại trả về `-1`.
# Hàm `add_student(student_list)` nhận vào danh sách học viên. Hàm thực hiện nhập dữ liệu, chuẩn hóa dữ liệu, kiểm tra trùng mã bằng hàm `find_student_by_id`, kiểm tra điểm bằng hàm `validate_score` rồi thêm học viên mới vào danh sách.
# Hàm `update_score(student_list)` nhận vào danh sách học viên. Hàm tìm học viên thông qua mã học viên, nếu tìm thấy sẽ cho nhập lại điểm mới và cập nhật dữ liệu. Nếu không tìm thấy sẽ hiển thị thông báo lỗi.
# Hàm `get_rank(average_score)` nhận vào điểm trung bình kiểu float và trả về chuỗi xếp loại. Nếu điểm trung bình từ 8 trở lên trả về "Giỏi", từ 6.5 đến dưới 8 trả về "Khá", từ 5 đến dưới 6.5 trả về "Trung bình", còn lại trả về "Yếu".
# Hàm `evaluate_students(student_list)` nhận vào danh sách học viên, tính điểm trung bình từng học viên, gọi hàm `get_rank()` để lấy xếp loại rồi hiển thị kết quả.
# Việc chia chương trình thành nhiều hàm nhỏ giúp mã nguồn dễ đọc, dễ bảo trì và dễ kiểm thử hơn. Mỗi hàm chỉ đảm nhận một nhiệm vụ riêng nên khi phát sinh lỗi có thể xác định vị trí nhanh chóng. Ngoài ra các hàm phụ trợ như `validate_score`, `find_student_by_id` hay `get_rank` có thể tái sử dụng ở nhiều chức năng khác nhau, tránh lặp lại code và giúp chương trình chuyên nghiệp hơn so với việc viết toàn bộ logic trong một vòng lặp while dài.
# # (2) Triển khai code

students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]


def display_menu():
    """Hiển thị menu"""
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")

def validate_score(score_input):
    """Kiểm tra điểm hợp lệ"""
    try:
        score = float(score_input)
        return 0 <= score <= 10
    except:
        return False

def find_student_by_id(student_list, student_id):
    """Tìm vị trí học viên theo mã"""
    for index, student in enumerate(student_list):
        if student["student_id"] == student_id:
            return index
    return -1

def input_score(message):
    """Nhập điểm hợp lệ"""
    while True:
        score = input(message)
        if validate_score(score):
            return float(score)
        print("Điểm không hợp lệ, phải là số từ 0 đến 10")


def display_students(student_list):
    """Hiển thị danh sách học viên"""
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return
    for index, student in enumerate(student_list, start=1):
        print(
            f"{index}. Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"Toán: {student['math_score']} | "
            f"Anh: {student['english_score']}"
        )

def add_student(student_list):
    """Thêm học viên mới"""
    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()
        if find_student_by_id(student_list, student_id) != -1:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break
    while True:
        name = input("Nhập tên học viên: ").strip()
        if name == "":
            print("Tên học viên không được để trống!")
        else:
            name = name.title()
            break
    math_score = input_score("Nhập điểm Toán: ")
    english_score = input_score("Nhập điểm Anh: ")
    student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    }
    student_list.append(student)
    print("Thêm học viên thành công!")

def update_score(student_list):
    """Cập nhật điểm học viên"""
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    index = find_student_by_id(student_list, student_id)
    if index == -1:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return
    student_list[index]["math_score"] = input_score("Nhập điểm Toán mới: ")
    student_list[index]["english_score"] = input_score("Nhập điểm Anh mới: ")
    print("Cập nhật điểm thành công!")

def get_rank(average_score):
    """Xếp loại học lực"""
    if average_score >= 8:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5:
        return "Trung bình"
    return "Yếu"

def evaluate_students(student_list):
    """Đánh giá học lực"""
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return
    for student in student_list:
        average = (
            student["math_score"] +
            student["english_score"]
        ) / 2
        rank = get_rank(average)
        print(
            f"Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"ĐTB: {average:.2f} | "
            f"Xếp loại: {rank}"
        )

while True:
    display_menu()
    choice = input("Nhập lựa chọn: ")
    match choice:
        case "1":
            display_students(students)
        case "2":
            add_student(students)
        case "3":
            update_score(students)
        case "4":
            evaluate_students(students)
        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

