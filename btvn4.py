print("=== Hệ thống khai báo nhân sự mời ===")
while True:
    employee_quantity = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    if(employee_quantity < 0):
        print("[LỖI] Số Lượng khong hợp Lệ! Vui Lòng nhập một con số lon hơn 0.")
    else:
        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {employee_quantity} nhân sự mới!")
        break
print("=== CHƯƠNG TRÌNH KẾT THÚC ===")