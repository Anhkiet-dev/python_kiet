from common.update_danhmuc import update_danhmuc

while True:
    madm=input("Ma danh muc")
    ten = input("Nhập vào tên danh mục")
    mota=input("Nhập vào mô tả")
    update_danhmuc(madm,ten,mota)
    con=input("TIẾP TUC y, THOAT THI NHAN KY TU BAT KY")
    if con=="y":
        break