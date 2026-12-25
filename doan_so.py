# Đoán số
import random
try:
    # Random số ngẫu nhiên
    so_tam = random.randint(1,20)

    while True:
        # Nhập vào số muốn đoán
        so = int(input("Nhập vào giá trị bạn đoán(1-20): "))
        # In ra số nhập nhỏ hay lớn hon số đoán
        if so < so_tam:
            print("Số bạn đoán nhỏ hơn số đúng")
        elif so > so_tam:
            print("Số bạn nhập lớn hơn số đúng")
        else:
            print("Bạn đã đoán đúng!")
            break
except ValueError:
    print("Lỗi: Vui lòng nhập một số nguyên hợp lệ.")

    