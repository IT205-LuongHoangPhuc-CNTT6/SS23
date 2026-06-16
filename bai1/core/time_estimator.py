from datetime import datetime, timedelta

def predict_eta(departure_str, distance_km, speed=60):
    # Chuyển chuỗi văn bản thành đối tượng datetime
    dep_time = datetime.strptime(departure_str, "%Y-%m-%d %H:%M:%S")
    
    # Tính số giờ cần thiết để di chuyển
    hours_needed = distance_km / speed
    
    # Cộng dồn thời gian di chuyển vào thời gian xuất phát
    eta = dep_time + timedelta(hours=hours_needed)
    return eta