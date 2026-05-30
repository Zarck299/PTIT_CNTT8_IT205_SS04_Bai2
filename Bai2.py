# Chức năng 1: Sử dụng vòng lặp chạy đúng 7 lần để yêu cầu người dùng nhập vào doanh thu của từng ngày (In rõ thông báo từ "Ngày 1" đến "Ngày 7").
# Chức năng 2: Sử dụng các biến tích lũy để tính toán:
# Tổng doanh thu của cả tuần.
# Doanh thu trung bình mỗi ngày trong tuần.
# Chức năng 3: Đếm xem có bao nhiêu ngày có doanh thu đạt từ 5,000,000 VND trở lên.

#Input: Số tiền từng ngày
#Output: Số ngày có doanh thu nhiều hơn 5000000
total_revenue = 0
day_count = 0

for day in range(1, 8):
    revenue = float(input(f"Nhập doanh thu ngày thứ {day}: "))

    total_revenue += revenue

    if revenue >= 5000000:
        day_count += 1

avg_revenue = total_revenue / 7

print(f"Tổng doanh thu cả tuần: {total_revenue}")
print(f"Doanh thu trung bình: {avg_revenue}")
print(f"Số ngày có doanh thu từ 5.000.000 VND trở lên: {day_count}")