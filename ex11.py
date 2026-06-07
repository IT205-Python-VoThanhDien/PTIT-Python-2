a = float(input("Nhập số a: "))
b = float(input("Nhập số b: "))
c = float(input("Nhập số c: "))

max_number = a

if b > max_number:
    max_number = b
if c > max_number:
    max_number = c

print(f"Số lớn nhất là: {max_number}")