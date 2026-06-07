n = int(input("Nhập số nguyên dương n: "))

factorial = 1

for i in range(1, n + 1):
    factorial *= i

print(f"Giai thừa của {n} là: {factorial}")