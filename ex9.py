balance = 10000000

withdraw_amount = int(input("Nhập số tiền muốn rút: "))

if withdraw_amount > balance:
    print("Giao dịch thất bại: Số tiền rút vượt quá số dư.")
elif withdraw_amount % 50000 != 0:
    print("Giao dịch thất bại: Số tiền rút phải chia hết cho 50.000.")
else:
    balance -= withdraw_amount
    print(f"Rút tiền thành công. Số dư hiện tại: {balance}")