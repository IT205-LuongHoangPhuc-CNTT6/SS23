def normalize_student_names(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("--- CHUẨN HÓA TÊN SINH VIÊN ---")
    for student in records:
        words = student["name"].split()
        normalized_name = " ".join([word.capitalize() for word in words])
        student["name"] = normalized_name
        print(f"{student['student_id']}: {student['name']}")
        
    print(">> Đã chuẩn hóa toàn bộ tên sinh viên.")