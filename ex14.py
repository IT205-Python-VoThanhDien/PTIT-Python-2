distance = float(input("Nhập số km khách đi: "))

total_fare = 0

if distance <= 1:
    total_fare = 15000
elif distance <= 10:
    total_fare = 15000 + (distance - 1) * 12000
else:
    total_fare = 15000 + 9 * 12000 + (distance - 10) * 10000

print(f"Tổng tiền phải trả: {int(total_fare)} VNĐ")