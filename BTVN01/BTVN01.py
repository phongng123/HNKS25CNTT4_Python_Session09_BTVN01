# phân tích lõi
# Sau khi chạy delivery_orders.insert(0, "GE000") thì danh sách sẽ đổi thành ['GE000', 'GE001', 'GE002', 'GE003-CANCEL', 'GE004'] vì insert(0, value) sẽ chèn phần tử vào đầu danh sách và đẩy các phần tử cũ sang phải.
# Sau khi chèn "GE000" vào đầu danh sách vị trí các phần tử đã thay đổi nên dòng trên đang sửa "GE001" chứ không phải "GE002"
# index 2
# vì remove() xóa theo giá trị, không phải theo vị trí
# delivery_orders.remove("GE003-CANCEL")
# pop()có tác dụng xóa phần tử khỏi danh sách, đồng thời trả về phần tử vừa bị xóa
# pop() được gọi nhưng kết quả không lưu vào biến nào
# transferred_order = delivery_orders.pop()

# sửa code
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

delivery_orders.append("GE004")

delivery_orders.insert(0, "GE000")

delivery_orders[2] = "GE002-UPDATED"

delivery_orders.remove("GE003-CANCEL")

transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)