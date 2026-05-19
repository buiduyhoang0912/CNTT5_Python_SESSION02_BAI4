"""
Giải pháp 1: Gộp điều kiện 
Giải pháp 2: Điều kiện lồng nhau 
* So sánh 
- giải pháp 1 : 
+ code ngắn gọn , độ phức tạp ít hơn , thông báo lỗi chung chung 
- giải pháp 2 : 
+ code dài dòng , độ phức tạp nhiều hơn , thông báo lỗi chi tiết hơn
* lựa chọn 
- lựa chọn 1 : thông báo lỗi chung chung nhưng khi bị bug sửa dễ hơn 
"""

Age = int(input("Nhập tuổi : "))
Systolic_Blood_Pressure = int(input("Nhập huyết áp tâm thu : "))
Pressure_Sugar = int(input("Nhập đường huyết : "))

print(f"Tuổi : {Age} - {"Đạt" if Age < 75 else "Không đạt"} ")
print(f"Huyết áp tâm thu : {Systolic_Blood_Pressure} - {"Đạt" if 90 <= Systolic_Blood_Pressure <= 140 else "Không đạt" }")
print(f"Nhập đường huyết : {Pressure_Sugar} - {"Đạt" if Pressure_Sugar < 150 else "Không đạt"}")

if Age < 75 and 90 <= Systolic_Blood_Pressure <= 140 and Pressure_Sugar < 150 :
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
else : 
    print("TỪ CHỐI PHẪU THUẬT")

