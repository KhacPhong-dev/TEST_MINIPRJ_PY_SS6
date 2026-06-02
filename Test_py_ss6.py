don_gia= int(input("Nhập vào đơn giá :"))
so_luong= int(input("Nhập vào số lượng:"))
tong= don_gia*so_luong
if tong >= 1000000:
    tong = tong - (tong *0.1)
    print(f"so tien sau khi giam la {tong}")
else:
    print("khong duoc giam gia")

count =0
is_login = True

while is_login:
    if count == 3:
        print("Tài khoản đã bị khóa!")
        break
        
    password = int(input("nhap password:"))
    if password == 123456:
        print( "Đăng nhập thành công!")
        break
    else:
        print("Mật khẩu sai, vui lòng nhập lại!")
        count +=1



tong_so_luong = 0
so_thung = 0

while True:
    so_luong = int(input("Nhập số lượng của thùng: "))

    if so_luong < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    elif so_luong == 0:
        break
    else:
        tong_so_luong += so_luong
        so_thung += 1

print("Tổng số thùng hàng hợp lệ đã đếm:", so_thung)
print("Tổng số lượng sản phẩm thu được:", tong_so_luong)