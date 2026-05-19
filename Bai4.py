age = input("Nhập tuổi bệnh nhân: ")
systolic_blood_pressure = input("Nhập huyết áp tâm thu (mmHg): ")
blood_sugar = input("Nhập đường huyết (mg/dL): ")
flag = False
if not age.strip() or not systolic_blood_pressure.strip() or not blood_sugar.strip():
    print("LỖI: Vui lòng nhập đầy đủ thông tin!")
    
else:
    age = int(age)
    systolic_blood_pressure = float(systolic_blood_pressure)
    blood_sugar = float(blood_sugar)
    if (age > 0 and age < 75) and (systolic_blood_pressure > 90 and systolic_blood_pressure < 140) and blood_sugar < 150:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else:
        print("KHÔNG ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
        
# Input: age: Tuổi bệnh nhân (Kiểu số nguyên - int)
# bp: Huyết áp tâm thu (Kiểu số nguyên - int)
# sugar: Đường huyết (Kiểu số nguyên - int)
# Output: Chuỗi thông báo kết quả xét duyệt hoặc báo lỗi dữ liệu.

# Độ ngắn gọn của code: * Giải pháp 1 (Flat Logic): Rất ngắn gọn, chỉ cần 1 câu lệnh if kết hợp toán tử and để kiểm tra tất cả các điều kiện y khoa cùng lúc.
# Giải pháp 2 (Nested If): Dài dòng, tốn nhiều câu lệnh vì phải tách riêng từng tiêu chí tuổi, huyết áp, đường huyết thành các cấp khác nhau.
# Độ phức tạp khi đọc code (Thụt lề): * Giải pháp 1 (Flat Logic): Thấp. Code phẳng, chỉ có 1 cấp thụt lề duy nhất giúp cấu trúc mạch lạc, dễ đọc từ trên xuống dưới.
# Giải pháp 2 (Nested If): Cao. Phải thụt lề lồng nhau nhiều cấp (deep nesting), dễ gây rối mắt ("kim tự tháp" code) và khó bảo trì.