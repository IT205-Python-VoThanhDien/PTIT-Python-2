is_logged_in = False

for i in range(3):
    
    username = input("Nhập Username: ")
    password = input("Nhập Password: ")

    if username == "admin" and password == "123456":
        print("Đăng nhập thành công")
        is_logged_in = True
        break
    else:
        attempts_left = 2 - i
        print(f"Sai tài khoản hoặc mật khẩu")
        if attempts_left > 0:
            print(f"Bạn còn {attempts_left} lần thử")

if not is_logged_in:
    print("\nBạn đã nhập sai quá 3 lần")