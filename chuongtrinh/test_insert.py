from common.insertdanhmuc import insert_danhmuc
while True:
    ten=input("Nhập vào tên danh mục")
    mota=input("Nhập vào mô tả")
    insert_danhmuc(ten,mota)
    con=input("TIẾP TUC y, THOAT THI NHAN KY TU BAT KY")
    if con=="y":
        break