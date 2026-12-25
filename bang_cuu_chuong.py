# Bảng cửu chương
so_nhap = int(input("Nhập vào bảng cửu chương "))
if 1 <= so_nhap <= 9:
    print(f"\nBảng cửu chương của {so_nhap}:")
    for i in range(1, 11): 
        result = so_nhap * i
        print(f"{so_nhap} x {i} = {result}")
else:
    print("Nhập sai!")

