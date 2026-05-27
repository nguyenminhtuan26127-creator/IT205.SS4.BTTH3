quantity = int(input("Nhập số lượng hóa đơn trong ca: "))

invoice_value_first = int(input("Nhập giá trị hóa đơn thứ 1: "))

invoice_value_max = invoice_value_first
invoice_value_min = invoice_value_first

for i in range(2, quantity + 1):
    invoice_value = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))

    if invoice_value < 0:
        print("Giá tiền nhập vào không hợp lý")
        continue

    if invoice_value > invoice_value_max:
        invoice_value_max = invoice_value

    if invoice_value < invoice_value_min:
        invoice_value_min = invoice_value

print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {invoice_value_max} VND")
print(f"Hóa đơn có giá trị thấp nhất: {invoice_value_min} VND")
