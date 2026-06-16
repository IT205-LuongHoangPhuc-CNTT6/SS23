import os

def safe_create_dir(path):
    # Tự động bỏ qua nếu thư mục đã tồn tại
    os.makedirs(path, exist_ok=True)