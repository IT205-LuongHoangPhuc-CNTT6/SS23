import os
from datetime import datetime  
import colorama
from utils.score_utils import calculate_average, classify_student

def display_student_scores(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")
    for i, student in enumerate(records, 1):
        avg = calculate_average(student["scores"])
        rank = classify_student(avg)
        
        print(f"{i}. [{student['student_id']}] {student['name']} | Điểm: {student['scores']} | ĐTB: {avg:.2f} - {rank}")
    print("-" * 33)

def export_learning_report(records, base_dir):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)
    passed = 0
    needs_improvement = 0
    
    for student in records:
        avg = calculate_average(student["scores"])
        if avg >= 5.0:
            passed += 1
        else:
            needs_improvement += 1
        file_path = os.path.join(base_dir, "learning_report.txt")
    
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("=== BÁO CÁO HỌC TẬP RIKKEI ACADEMY ===\n")
            f.write(f"Thời gian tạo: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("-" * 38 + "\n")
            f.write(f"Tổng số sinh viên: {total_students}\n")
            f.write(f"Số sinh viên đạt yêu cầu: {passed}\n")
            f.write(f"Số sinh viên cần cải thiện: {needs_improvement}\n")
            
        print("--- XUẤT BÁO CÁO HỌC TẬP ---")
        print(f"Tổng số sinh viên: {total_students}")
        print(f"Số sinh viên đạt yêu cầu: {passed}")
        print(f"Số sinh viên cần cải thiện: {needs_improvement}")
        print(colorama.Fore.GREEN + ">> Đã xuất báo cáo ra file learning_report.txt" + colorama.Style.RESET_ALL)
    except Exception as e:
        print(colorama.Fore.RED + f"Lỗi khi xuất file: {e}" + colorama.Style.RESET_ALL)