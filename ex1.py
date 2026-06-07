employee_name = input("Nhập họ tên nhân viên: ")
working_hours = float(input("Nhập số giờ làm việc: "))
hourly_wage = float(input("Nhập lương mỗi giờ: "))

monthly_salary = working_hours * hourly_wage

print(f"Lương tháng của nhân viên {employee_name} là: {monthly_salary}")