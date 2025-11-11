from mysql.connector import Error

from ketnoidb.ketnoi_mysql import connect_mysql


# 🧾 Hàm lấy danh sách tất cả danh mục
def get_all_danhmuc():
    try:
        connection = connect_mysql()
        if connection is None:
            return

        cursor = connection.cursor(dictionary=True)  # Trả về dạng dict (dễ đọc)
        sql = "SELECT * FROM danhmuc"
        cursor.execute(sql)
        result = cursor.fetchall()

        if result:
            print("📂 Danh sách danh mục:")
            for row in result:
                print(f" - ID: {row['madm']}, Tên: {row['tendm']}, Mô tả: {row['mota']}")
        else:
            print("⚠️ Không có danh mục nào trong cơ sở dữ liệu!")

        return result

    except Error as e:
        print(f"❌ Lỗi khi lấy danh sách danh mục: {e}")
        return None

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
