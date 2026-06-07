average_score = float(input("Nhập điểm trung bình: "))

if average_score >= 8:
    grade = "Giỏi"
elif average_score >= 6.5:
    grade = "Khá"
elif average_score >= 5:
    grade = "Trung bình"
else:
    grade = "Yếu"

print(f"Xếp loại học lực: {grade}")