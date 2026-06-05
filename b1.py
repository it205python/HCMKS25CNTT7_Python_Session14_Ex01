""" (1) Phân tích lỗi Hãy trả lời các câu hỏi sau:
Quan sát dòng gọi hàm: calculate_final_price(100000, 15000, 0.1). 
Theo định nghĩa hàm ban đầu, giá trị 15000 đang được gán cho tham số nào? -> đang được gán cho giá trị của discount
Giá trị 0.1 đang được gán cho tham số nào?  -> được gán cho giá trị shipping_fee
Việc gán sai tham số ở câu 1 đã dẫn đến công thức toán học bị sai lệch như thế nào khiến kết quả in ra là một số âm? price bé hơn số tiền được giảm giá
(Gợi ý: giải thích phép nhân đang diễn ra).
Vì sao dòng lệnh final_payment = order_total + 5000 lại gây ra lỗi TypeError? vì none + int đang là 2 kiểu dữ liệu khác nhau
Biến order_total đang mang giá trị gì? -> đang mang giá trị none
Tại sao nó lại mang giá trị đó? -> hàm không trả về giá trị mà chỉ đang in ra kết quả
Sự khác biệt giữa việc dùng print(total) và return total trong một hàm là gì? print(): dùng để in ra, return là trả về 1 giá trị và dùng kết quả đó cho phép tính kế tiếp
Cần sửa đổi hàm calculate_final_price như thế nào để biến order_total nhận được kết quả tính toán chính xác thay vì gây lỗi? 
-> return total để có kết quả tính toán và truyền đúng thứ tự tham số
"""

# (2) Sửa lỗi Viết lại source code đúng chuẩn. Đảm bảo hệ thống hoạt động chính xác theo yêu cầu:
# Truyền đúng thứ tự tham số.
# Hàm trả về được kết quả.
# Console in ra đúng 1 dòng duy nhất: Khách hàng cần thanh toán: 110000.0
# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total
    # Hàm đang kết thúc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
order_total = calculate_final_price(100000, 0.1, 15000)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)