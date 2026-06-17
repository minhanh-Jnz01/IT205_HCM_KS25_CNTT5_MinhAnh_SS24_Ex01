'''
1. Việc gán trực tiếp order_table1.total_amount = 0 từ bên ngoài đang vi phạm tính chất cốt lõi nào?
--> Vi phạm tính đóng gói (Encapsulation) vì thuộc tính total_amount đang để public nên có thể bị truy cập và chỉnh sửa trực tiếp từ bên ngoài.

2. Để ngăn chặn việc truy cập và gán giá trị tự do từ bên ngoài, ta cần đổi tên thuộc tính total_amount thành gì để kích hoạt cơ chế Name Mangling trong Python?
--> Đổi từ total_amount thành __total_amount để kích hoạt cơ chế Name Mangling trong Python.

3. Sau khi đã che giấu thuộc tính total_amount, nếu muốn các phần khác của chương trình vẫn có thể xem được tổng tiền (chỉ đọc, không được sửa), ta cần dùng 
Decorator nào ?
--> Sử dụng decorator @property để cho phép đọc giá trị một cách an toàn nhưng không cho phép sửa trực tiếp.

4. Tại dòng lệnh self.vat_rate = new_rate trong hàm update_vat_rate, Python thực chất đang làm hành động gì? (Gợi ý: Trả lời dựa trên sự khác nhau giữa biến 
Instance và biến Class).
--> Python không thay đổi Class Attribute vat_rate mà tạo ra một Instance Attribute mới tên vat_rate cho riêng đối tượng hiện tại, che khuất (shadow) Class Attribute.

5. Để phương thức cập nhật thuế có thể thay đổi biến vat_rate cho toàn bộ các hóa đơn (đối tượng) trong cửa hàng, ta phải cấu trúc lại hàm update_vat_rate bằng 
Decorator nào và thay tham số self bằng tham số gì?
--> Sử dụng decorator @classmethod và thay tham số self bằng cls để cập nhật Class Attribute cho toàn bộ đối tượng của lớp.
'''

# Hệ thống quản lý hóa đơn Rikkei Coffee
class CoffeeOrder:
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    @property
    def total_amount(self):
        return self.__total_amount

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    def calculate_final_bill(self):
        return self.__total_amount + (self.__total_amount * CoffeeOrder.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate):
        cls.vat_rate = new_rate


# --- KIỂM CHỨNG HỆ THỐNG ---

order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

order_table1.add_item(50000)
order_table2.add_item(30000)

try:
    order_table1.total_amount = 0
except AttributeError:
    print("Không thể chỉnh sửa trực tiếp tổng tiền hóa đơn!")

CoffeeOrder.update_vat_rate(0.08)

print(f"Tổng tiền gốc Bàn 1: {order_table1.total_amount} VNĐ")
print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill()} VNĐ")
print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate}")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate}")