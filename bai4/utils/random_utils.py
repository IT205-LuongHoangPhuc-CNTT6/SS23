import random
import string as str_lib  

def generate_assignment_code():
    print("--- SINH MÃ BÀI TẬP ---")
    characters = str_lib.ascii_uppercase + str_lib.digits
    random_chars = "".join(random.choices(characters, k=4))
    
    code = f"PY-{random_chars}"
    print(f"Mã bài tập của bạn là: {code}")