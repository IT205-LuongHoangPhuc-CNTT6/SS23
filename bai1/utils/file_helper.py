import os

def create_log_dir(dir_name):
    # Kiểm tra nếu thư mục chưa tồn tại thì mới tạo để tránh lỗi FileExistsError
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)
