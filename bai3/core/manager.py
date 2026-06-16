from datetime import datetime
from utils.input_helper import validate_check

def check_duplicate_id(flight_id, flight_list):
    flight_id = flight_id.strip().upper()
    for f in flight_list:
        if f["flight_id"].upper() == flight_id:
            return True
    return False

def add_new_flight(flights):
    print("\n----- TIẾP NHẬN CHUYẾN BAY MỚI -----")
    flight_id = validate_check("Nhập mã chuyến bay: ", "string").upper()
    
    if check_duplicate_id(flight_id, flights):
        print(f"[LỖI] Mã chuyến bay {flight_id} đã tồn tại trong hệ thống!")
        return

    passengers = validate_check("Nhập số lượng hành khách: ", "money")
    depart_time_str = validate_check("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ", "string")
    
    try:
        datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
    except ValueError:
        print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")
        return

    duration = validate_check("Nhập số phút bay: ", "money")

    new_flight = {
        "flight_id": flight_id,
        "passengers": passengers,
        "depart_time": depart_time_str,
        "duration_min": duration
    }
    flights.append(new_flight)
    print(f">> Thêm chuyến bay {flight_id} thành công!")