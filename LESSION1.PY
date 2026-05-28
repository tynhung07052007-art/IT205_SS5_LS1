# BÁO CÁO DOANH THU CHI NHÁNH 
# Phân tích lỗi
# Nguyên nhân: Code cũ duyệt vòng lặp ngoài theo tháng, vòng lặp trong theo chi nhánh.
# In ra kết quả hiển thị gom dữ liệu theo tháng, không gom theo chi nhánh.
# Yêu cầu nghiệp vụ:
# Vòng lặp ngoài phải duyệt chi nhánh.
# Vòng lặp trong phải duyệt tháng.
# Hậu quả: Báo cáo bị đảo ngược thứ tự, gây khó khăn khi so sánh doanh thu từng chi nhánh qua các tháng.
# (3) Giải thích logic code ĐÃ SỬA 
# branch_count: số chi nhánh nhập từ người dùng.
# month_count = 3: cố định 3 tháng gần nhất.
# Vòng lặp ngoài: for branch in range(1, branch_count + 1) → duyệt từng chi nhánh.
# Vòng lặp trong: for month in range(1, month_count + 1) → duyệt từng tháng của chi nhánh đó.
# revenue: nhập doanh thu cho chi nhánh và tháng tương ứng.
# result: cộng dồn chuỗi báo cáo để in ra cuối cùng.
# Sửa lỗi


branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3  

result = ""
branch_totals = [0] * branch_count
month_totals = [0] * month_count

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))
        result += f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n"
        branch_totals[branch - 1] += revenue
        month_totals[month - 1] += revenue

print("\n--- BÁO CÁO DOANH THU ---")
print(result)

print("--- TỔNG DOANH THU THEO CHI NHÁNH ---")
for i, total in enumerate(branch_totals, start=1):
    print(f"Chi nhánh {i}: {total} triệu đồng")

print("--- TỔNG DOANH THU THEO THÁNG ---")
for i, total in enumerate(month_totals, start=1):
    print(f"Tháng {i}: {total} triệu đồng")
