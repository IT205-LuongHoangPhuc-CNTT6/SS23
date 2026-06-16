def validate_check(prompt: str, input_type: str = "string"):
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("Dữ liệu không được để trống!!!")
            continue

        if input_type == "money":
            try:
                value = int(user_input)
                if value < 0:
                    print("Số lượng/Giá trị không được nhập số âm!!!")
                    continue
                return value
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!!!")

        if input_type == "hours":
            try:
                value = int(user_input)
                if value < 0 or value > 200:
                    print("Số giờ phải nằm trong khoảng 0h - 200h!")
                    continue
                return value
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!!!")

        return user_input