# 1️, Input / Output
# Input từ lễ tân
# name : họ tên bệnh nhân (string)
# age : tuổi bệnh nhân (int)
# Output mong muốn

# Nếu dữ liệu hợp lệ → in phiếu khám

# ===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====
# Tên bệnh nhân: ...
# Tuổi: ...
# Phân luồng: ...

# Nếu dữ liệu lỗi → chỉ in lỗi và kết thúc

# LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!
# 2, Ý tưởng xử lý

# Chương trình phải đi theo đúng thứ tự:

# Nhập dữ liệu
#       ↓
# Kiểm tra dữ liệu (VALIDATION)  ← cực kỳ quan trọng
#       ↓ hợp lệ
# Phân luồng ưu tiên theo tuổi
#       ↓
# In phiếu khám

# Quy tắc: Luôn kiểm tra lỗi trước khi xử lý nghiệp vụ

# 3️, Quy tắc nghiệp vụ phân luồng
# Điều kiện	Kết quả
# age < 6	ƯU TIÊN – Bệnh nhi
# age >= 80	ƯU TIÊN – Người cao tuổi
# còn lại	KHÁM THƯỜNG

print("=== HỆ THỐNG PHÂN LUỒNG BỆNH NHÂN ===")

name = input("Nhập họ tên bệnh nhân: ")
age = int(input("Nhập tuổi bệnh nhân: "))

if name.strip() == "" or age < 0 or age > 150:
    print("\nLỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    exit()

if age < 6:
    result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
elif age >= 80:
    result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
else:
    result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
print("Tên bệnh nhân:", name)
print("Tuổi:", age)
print("Phân luồng:", result)
print("====================================")