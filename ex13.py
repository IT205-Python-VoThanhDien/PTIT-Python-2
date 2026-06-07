secret_number = 7

while True:
    guess = int(input("Nhập số dự đoán: "))
    
    if guess == secret_number:
        print("Bạn đã đoán đúng!")
        break
    else:
        print("Sai rồi, hãy thử lại.")