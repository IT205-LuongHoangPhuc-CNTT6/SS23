import os

def create_log_folder(base_path):
    print("\n----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")
    folder_path = os.path.join(base_path, "aviation_logs")
    
    if os.path.exists(folder_path):
        print("[SYSTEM] Thư mục đã tồn tại, bỏ qua bước khởi tạo")
    else:
        print("[SYSTEM] Thư mục 'aviation_logs' chưa tồn tại. Đang tiến hành khởi tạo...")
        os.mkdir(folder_path)
        print("[SYSTEM] Tạo thư mục thành công!")