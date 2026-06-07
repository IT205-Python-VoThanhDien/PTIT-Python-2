unit_price = float(input("Nhập đơn giá: "))
quantity = int(input("Nhập số lượng: "))

total_amount = unit_price * quantity

if total_amount > 500000:
    final_amount = total_amount * 0.9
else:
    final_amount = total_amount

print(f"Số tiền phải thanh toán: {final_amount}")