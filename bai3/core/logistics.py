import math

def show_logistics(flights):
    print("\n----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----")
    if not flights:
        print("Hệ thống chưa có dữ liệu chuyến bay.")
        return

    for i, f in enumerate(flights, 1):
        water_boxes = math.ceil(f["passengers"] / 10)
        print(f"{i}. Mã: {f['flight_id']} | Khởi hành: {f['depart_time']} | Số khách: {f['passengers']} | Dự phòng: {water_boxes} thùng nước.")