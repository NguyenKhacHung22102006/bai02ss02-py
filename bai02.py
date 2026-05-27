donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight: "))
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
# Xác định toán tử logic đang bị sử dụng sai:
# Hệ thống đang sử dụng sai toán tử or. Trong thực tế, điều kiện y tế để hiến máu yêu cầu người hiến phải thỏa mãn đồng thời cả hai tiêu chí: đủ tuổi (từ 18 trở lên) VÀ đủ cân nặng (từ 50kg trở lên). Việc dùng or sẽ khiến hệ thống lọt những trường hợp nguy hiểm (ví dụ: trẻ em 12 tuổi nhưng nặng 55kg, hoặc người lớn 25 tuổi nhưng chỉ nặng 40kg). Toán tử đúng cần dùng ở đây phải là and.

# Dò luồng thực thi (trace code) với test case: donor_age = 16, donor_weight = 55:

# Chương trình yêu cầu nhập liệu và gán 16 cho biến donor_age, gán 55.0 cho biến donor_weight.

# Chương trình đi vào câu lệnh if và đánh giá biểu thức điều kiện: donor_age >= 18 or donor_weight >= 50.

# Thay số vào, ta có biểu thức: 16 >= 18 or 55 >= 50.

# Đánh giá từng vế: 16 >= 18 là Sai (False). 55 >= 50 là Đúng (True).

# Áp dụng toán tử or: False or True sẽ cho ra kết quả cuối cùng là True.

# Vì điều kiện tổng tổng quát là True, chương trình lọt vào khối lệnh if và in ra thông báo được phép hiến máu: "Result: ELIGIBLE. Please proceed to the blood donation room.".

# Bỏ qua nhánh else và kết thúc luồng rẽ nhánh. (Dẫn đến kết quả sai logic y tế nghiêm trọng).

# Giải thích sự khác biệt giữa toán tử and và or:

# Toán tử and (VÀ): Yêu cầu tính chặt chẽ. Biểu thức chỉ trả về kết quả True khi TẤT CẢ các điều kiện thành phần đều phải là True. Nếu có bất kỳ một điều kiện nào False, toàn bộ biểu thức sẽ lập tức mang giá trị False.

# Toán tử or (HOẶC): Yêu cầu tính linh hoạt. Biểu thức sẽ trả về kết quả True nếu có ÍT NHẤT MỘT điều kiện thành phần là True. Nó chỉ trả về False khi toàn bộ các điều kiện đều False.