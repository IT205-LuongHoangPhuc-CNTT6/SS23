from datetime import datetime, timedelta
from utils.input_helper import validate_check

def calculate_eta(flights):
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    search_id = validate_check("Nhập mã chuyến bay cần tính: ", "string").upper()
    
    target_flight = None
    for f in flights:
        if f["flight_id"].upper() == search_id:
            target_flight = f
            break
            
    if not target_flight:
        print(f"[LỖI] Không tìm thấy chuyến bay {search_id}")
        return
        
    depart_time = datetime.strptime(target_flight["depart_time"], "%Y-%m-%d %H:%M:%S")
    duration = timedelta(minutes=target_flight["duration_min"])
    eta = depart_time + duration
    
    print(f"-> Chuyến bay {search_id} cất cánh lúc: {target_flight['depart_time']}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}")