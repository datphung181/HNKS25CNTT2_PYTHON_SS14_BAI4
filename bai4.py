student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def get_rank(average_score):
    if average_score >= 8:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5:
        return "Trung bình"
    else:
        return "Yếu"
    
def display_grades(records):
    if not  records:
        print("Danh sách đang trống!!!!")
        return
    print("--- BẢNG ĐIỂM SINH VIÊN ---")
    for index, student in enumerate(records, start=1):
        avg = (student['math'] + student['physics'] + student['chemistry'] ) / 3
        print(f"{index}. {f'[{student['student_id']}] {student['name']}':<20}    | Toán: {student['math']} | Lý: {student['physics']} | Hóa: {student['chemistry']} | ĐTB: {avg:.1f} - {get_rank(avg)}")

    print('---------------------------')
    
    
def find_student_by_id(id_input, student_list):
    if not student_list:
        print("Danh sách đang trống!!!!")
        return
    for index, stu in enumerate(student_list):
        if stu['student_id'] == id_input:
            return index

    return False

def validate_score(score_input):
    if score_input < 0 or score_input > 10:
        print("Điểm nhập vào phải > 0 hoặc < 10")
        return False
    else: 
        return True
    
def update_student_score(records):
    if not  records:
        print("Danh sách đang trống!!!!")
        return
    
    id_input = input("Mã Học Viên: ").strip().upper()
    if find_student_by_id(id_input, records) is False:
        print(f"Không tìm thấy học viên mang mã {id_input}!!")
        return 
    index = find_student_by_id(id_input, records)
    subject = input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
    if subject not in ('1', '2', '3'):
        print("Môn học không tồn tại")
        return
    while True:
        new_score = input("Nhập Điểm mới: ")
        if new_score.count(".") <= 1 and new_score.replace(".", "").isdigit():
            new_score = float(new_score)
        else:
            print("Điểm không hợp lệ")
            continue
        
        if validate_score(new_score):
            break
    
    if subject == '1':
        subject = "Toán"
        records[index]['math'] = new_score
    elif subject == '2':
        subject = "Lý"
        records[index]['physics'] = new_score
    elif subject == '3':
        subject = "Hóa"
        records[index]['chemistry'] = new_score
    
    print(f">> Đã cập nhật điểm {subject} của sinh viên '{records[index]['name']}' thành {new_score}.")
    
    
def generate_report(records):
    if not records:
        print("Danh sách đang trống!!!!")
        return
    pass_count = 0
    for student in records:
        avg = (student['math'] + student['physics'] + student['chemistry'] ) / 3
        if avg > 5:
            pass_count +=1
        
    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {len(records)}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {pass_count} sinh viên (Chiếm {(pass_count / len(records) * 100):.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {len(records)- pass_count} sinh viên (Chiếm {((len(records)- pass_count) / len(records) * 100):.2f}%)")
    
    
def find_valedictorian(records):
    if not records:
        print("Danh sách đang trống!!!!")
        return
    
    max_score = 0
    is_max = 0
    for index, student in enumerate(records):
        avg = (student['math'] + student['physics'] + student['chemistry'] ) / 3
        if avg > max_score:
            is_max = index
            max_score = avg
            
    return is_max        
    
            
while True:
    choice = input('''
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
1. Xem bảng điểm và học lực
2. Cập nhật điểm thi sinh viên
3. Báo cáo thống kê (Đỗ/Trượt)
4. Tìm sinh viên Thủ khoa
5. Thoát chương trình
======================================================
Chọn chức năng (1-5): ''')
    
    match choice:
        case '1':
            display_grades(student_records)
        case '2':
            update_student_score(student_records)
        case '3':
            generate_report(student_records)
        case  '4':
            stu_max = find_valedictorian(student_records)
            avg = (student_records[stu_max]['math'] + student_records[stu_max]['physics'] + student_records[stu_max]['chemistry'] ) / 3
            print(f'''
--- VINH DANH THỦ KHOA ---
Sinh viên: {student_records[stu_max]['name']} (Mã: {student_records[stu_max]['student_id']})
Điểm Trung Bình: {avg:.2f}
Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!
--------------------------''')
            
        case '5':
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        case _:
            print("Lỗi cú pháp!!!")