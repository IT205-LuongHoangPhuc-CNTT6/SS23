import os
import colorama
from data.student import student_records
from reports.report_generator import display_student_scores, export_learning_report
from utils.string_utils import normalize_student_names
from utils.random_utils import generate_assignment_code

colorama.init()

def validate_check(prompt: str, input_type: str = "string"):
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("Dữ liệu không được để trống!!!")
            continue

        if input_type == "money":
            try:
                value = int(user_input)
                if value < 0:
                    print("Số tiền không được nhập số âm!!!")
                    continue
                return value
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!!!")

        if input_type == "hours":
            try:
                value = int(user_input)
                if value < 0 or value > 200:
                    print("Số giờ làm kpahir nằm trong khoảng 60h - 200h!")
                    continue
                return value
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!!!")

        return user_input

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    while True:
        print("\n===== HỆ THỐNG TIỆN ÍCH HỌC TẬP RIKKEI ACADEMY =====")
        print("1. Xem danh sách sinh viên và điểm trung bình")
        print("2. Chuẩn hóa tên sinh viên")
        print("3. Sinh mã bài tập ngẫu nhiên")
        print("4. Xuất báo cáo học tập")
        print("5. Thoát chương trình")
        print("====================================================")
        
        choice = validate_check("Chọn chức năng (1-5): ", "string")
        
        match choice:
            case "1":
                display_student_scores(student_records)
            case "2":
                normalize_student_names(student_records)
            case "3":
                generate_assignment_code()
            case "4":
                export_learning_report(student_records, base_dir)
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 5.")

if __name__ == "__main__":
    main()