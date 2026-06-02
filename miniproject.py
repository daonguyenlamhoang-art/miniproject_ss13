ds_nvien = []
id_moi = 101

while True:
    print("\n===== Quản Lý Nhân Sự =====")
    print("1. Thêm nhân viên mới")
    print("2. Danh sách nhân viên")
    print("3. Tìm kiếm nhân viên")
    print("4. Xóa nhân viên khỏi hệ thống")
    print("5. Thoát chương trình")

    chon = input("Nhap lua chon: ")

    if chon == "1":
        ten = input("Nhap ten nhan vien: ")

        while ten == "":
            print("Ten khong duoc de trong!")
            ten = input("Nhap lai ten: ")

        luong = float(input("Nhap muc luong: "))

        while luong <= 0:
            print("Luong phai lon hon 0!")
            luong = float(input("Nhap lai muc luong: "))

        nv = {
            "id": id_moi,
            "name": ten,
            "salary": luong
        }
        ds_nvien.append(nv)
        print("Thêm nhân viên thành công ID:", id_moi)
        id_moi += 1

    elif chon == "2":
        if len(ds_nvien) == 0:
            print("Chưa có dữ liệu nhân sự")
        
        