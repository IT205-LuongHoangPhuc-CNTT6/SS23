from datetime import datetime

def parse_and_inspect_date(date_str):
    try:
        # Cố gắng chuyển đổi chuỗi thành đối tượng datetime
        parsed_date = datetime.strptime(date_str, "%Y-%m-%d")
        return True, parsed_date
    except ValueError:
        # Bắt lỗi ValueError khi ngày tháng không có thực
        return False, f"Định dạng ngày upload '{date_str}' không tồn tại"