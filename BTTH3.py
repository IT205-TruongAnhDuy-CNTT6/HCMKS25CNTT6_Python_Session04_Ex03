bill_count = int(input("Nhập số Lượng hóa đơn trong ca: "))
max = 0
min = 0
for i in range(1, bill_count + 1):
    price = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))
    if price > max: max = price
    if min == 0: min = price
    elif price < min: min = price
print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {max} VND")
print(f"Hóa đơn có giá trị thấp nhất: {min} VND")