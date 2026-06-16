import math

def calculate_distance(lat1, lon1, lat2, lon2):
    # Bán kính Trái Đất (km)
    R = 6371.0 

    # Chuyển đổi tọa độ từ độ sang radian
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)

    # Chênh lệch tọa độ
    dlon = lon2_rad - lon1_rad
    dlat = lat2_rad - lat1_rad

    # Áp dụng công thức Haversine
    a = math.sin(dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2)**2
    c = 2 * math.asin(math.sqrt(a))

    distance = R * c
    return distance