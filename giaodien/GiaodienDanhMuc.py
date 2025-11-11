import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from mysql.connector import Error

from ketnoidb.ketnoi_mysql import connect_mysql


# ======== HÀM LOAD DỮ LIỆU =========
def load_data():
    for row in tree.get_children():
        tree.delete(row)

    conn = connect_mysql()
    if conn is None:
        return

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM danhmuc")
    for row in cursor.fetchall():
        tree.insert("", "end", values=row)
    conn.close()


# ======== HÀM THÊM =========
def add_data():
    ten = entry_ten.get().strip()
    mota = entry_mota.get().strip()

    if not ten:
        messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập tên danh mục!")
        return

    conn = connect_mysql()
    if conn:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO danhmuc (tendm, mota) VALUES (%s, %s)", (ten, mota))
        conn.commit()
        conn.close()
        messagebox.showinfo("Thành công", "Đã thêm danh mục mới!")
        load_data()
        entry_ten.delete(0, tk.END)
        entry_mota.delete(0, tk.END)


# ======== HÀM XÓA =========
def delete_data():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn danh mục cần xóa!")
        return

    result = messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa danh mục này?")
    if not result:
        return

    madm = tree.item(selected[0], "values")[0]

    conn = connect_mysql()
    if conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM danhmuc WHERE madm = %s", (madm,))
        conn.commit()
        conn.close()
        messagebox.showinfo("Thành công", "Đã xóa danh mục!")
        load_data()


# ======== HÀM SỬA =========
def update_data():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn danh mục cần sửa!")
        return

    madm = tree.item(selected[0], "values")[0]
    ten = entry_ten.get().strip()
    mota = entry_mota.get().strip()

    if not ten:
        messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập tên danh mục!")
        return

    conn = connect_mysql()
    if conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE danhmuc SET tendm=%s, mota=%s WHERE madm=%s", (ten, mota, madm))
        conn.commit()
        conn.close()
        messagebox.showinfo("Thành công", "Đã cập nhật danh mục!")
        load_data()


# ======== HÀM CHỌN DÒNG =========
def on_tree_select(event):
    selected = tree.selection()
    if selected:
        values = tree.item(selected[0], "values")
        entry_ten.delete(0, tk.END)
        entry_mota.delete(0, tk.END)
        entry_ten.insert(0, values[1])
        entry_mota.insert(0, values[2])


# ======== GIAO DIỆN TKINTER =========
root = tk.Tk()
root.title("Quản lý Danh mục Sản phẩm")
root.geometry("700x450")
root.resizable(False, False)

# Tiêu đề
title = tk.Label(root, text="🛍️ QUẢN LÝ DANH MỤC", font=("Arial", 18, "bold"))
title.pack(pady=10)

# Khung nhập liệu
frame_input = tk.Frame(root)
frame_input.pack(pady=10)

tk.Label(frame_input, text="Tên danh mục:").grid(row=0, column=0, padx=5, pady=5)
entry_ten = tk.Entry(frame_input, width=30)
entry_ten.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_input, text="Mô tả:").grid(row=1, column=0, padx=5, pady=5)
entry_mota = tk.Entry(frame_input, width=30)
entry_mota.grid(row=1, column=1, padx=5, pady=5)

# Nút chức năng
frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)

btn_add = tk.Button(frame_btn, text="➕ Thêm", width=12, command=add_data)
btn_add.grid(row=0, column=0, padx=5)

btn_update = tk.Button(frame_btn, text="✏️ Sửa", width=12, command=update_data)
btn_update.grid(row=0, column=1, padx=5)

btn_delete = tk.Button(frame_btn, text="🗑️ Xóa", width=12, command=delete_data)
btn_delete.grid(row=0, column=2, padx=5)

btn_refresh = tk.Button(frame_btn, text="🔄 Tải lại", width=12, command=lambda: load_data())
btn_refresh.grid(row=0, column=3, padx=5)

# Bảng hiển thị danh mục
tree = ttk.Treeview(root, columns=("madm", "tendm", "mota"), show="headings", height=10)
tree.heading("madm", text="ID")
tree.heading("tendm", text="Tên danh mục")
tree.heading("mota", text="Mô tả")
tree.column("madm", width=50)
tree.column("tendm", width=200)
tree.column("mota", width=350)
tree.pack(pady=10)

tree.bind("<<TreeviewSelect>>", on_tree_select)

# Load dữ liệu khi khởi động
load_data()

root.mainloop()
