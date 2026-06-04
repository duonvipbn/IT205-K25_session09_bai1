'''
Phân tích lỗi
delivery_orders.insert(0, "GE000"): Chèn "GE000" vào đầu, đẩy các phần tử cũ sang phải.

Sửa sai vị trí: Sau khi chèn "GE000", giá trị "GE002" bị đẩy từ index 1 sang index 2. Dùng delivery_orders[1] sẽ sửa nhầm "GE001" thành "GE002-UPDATED".

Lỗi remove(3): Phương thức remove() xóa theo giá trị, không phải theo index. Trong danh sách không có giá trị nào bằng số 3 nên báo lỗi ValueError.

Xóa "GE003-CANCEL": Dùng delivery_orders.remove("GE003-CANCEL").

Tác dụng của pop(): Xóa phần tử cuối cùng ra khỏi danh sách và trả về giá trị đó.

Lỗi biến transferred_order: Do code cũ gọi delivery_orders.pop() nhưng không gán kết quả vào biến, dẫn đến biến này chưa được khởi tạo khi in.

Cách lưu bằng pop(): Dùng lệnh transferred_order = delivery_orders.pop().

'''

delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

delivery_orders.append("GE004")

delivery_orders.insert(0, "GE000")

delivery_orders[2] = "GE002-UPDATED"

delivery_orders.remove("GE003-CANCEL")

transferred_order = delivery_orders.pop()

print("Danh sach don hang con lai:", delivery_orders)
print("Don hang duoc ban giao:", transferred_order)