n = int(input("Nhập số nguyên dương n: "))

total_sum = 0

for i in range(1, n + 1):
    total_sum += i

print(f"Tổng các số từ 1 đến {n} là: {total_sum}")