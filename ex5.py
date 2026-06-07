n = int(input("Nhập n: "))

count = 0

for i in range(1, n + 1):
    if i % 3 == 0:
        count += 1

print(f"Có {count} số từ 1 đến {n} chia hết cho 3.")