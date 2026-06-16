import os
from utils.input_helper import validate_check
from core.logistics import show_logistics
from core.manager import add_new_flight
from utils.time_helper import calculate_eta
from utils.file_helper import create_log_folder

flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
]

def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    while True:
        print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
        print("1. Hiển thị lịch trình và Thống kê hậu cần")
        print("2. Tiếp nhận chuyến bay mới")
        print("3. Tính thời gian hạ cánh dự kiến (ETA)")
        print("4. Khởi tạo thư mục lưu trữ log hệ thống")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = validate_check("Nhập lựa chọn của bạn: ", "string")
        
        match choice:
            case "1":
                show_logistics(flights)
            case "2":
                add_new_flight(flights)
            case "3":
                calculate_eta(flights)
            case "4":
                # Truyền đường dẫn tuyệt đối vào hàm khởi tạo
                create_log_folder(base_dir)
            case "5":
                print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()