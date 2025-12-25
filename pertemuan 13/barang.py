import mysql.connector

# Koneksi ke database
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="my_oop_database"
)

mycursor = mydb.cursor()

class Barang:
    @staticmethod
    def insert_data(id_barang, nama, stok, harga, kategori):
        sql = "INSERT INTO barang (id, nama, stok, harga, kategori) VALUES (%s, %s, %s, %s, %s)"
        val = (id_barang, nama, stok, harga, kategori)
        try:
            mycursor.execute(sql, val)
            mydb.commit()
            print(mycursor.rowcount, "Data berhasil ditambahkan...")
        except mysql.connector.Error as err:
            print("Error:", err)

    @staticmethod
    def select_data_by_id(val1):
        sql = "SELECT id, nama, stok, harga, kategori FROM barang WHERE id = %s"
        val = (val1,) 
        mycursor.execute(sql, val)
        myresult = mycursor.fetchone()
        return myresult
    
    @staticmethod
    def update_data(nama, stok, harga, kategori, id_barang):
        sql = "UPDATE barang SET nama = %s, stok=%s, harga = %s, kategori = %s WHERE id = %s"
        val = (nama, stok, harga, kategori, id_barang)
        try:
            mycursor.execute(sql, val)
            mydb.commit()
            print(mycursor.rowcount, "Data berhasil diupdate.")
        except mysql.connector.Error as err:
            print("Error:", err)

    @staticmethod
    def delete_data(val1):
        sql = "DELETE FROM barang WHERE id = %s"
        val = (val1,)
        try:
            mycursor.execute(sql, val)
            mydb.commit()
            print(mycursor.rowcount, "Data berhasil dihapus.")
        except mysql.connector.Error as err:
            print("Error:", err)

    @staticmethod
    def get_all_data():
        sql = "SELECT id, nama, harga, stok, kategori FROM barang"
        mycursor.execute(sql)
        return mycursor.fetchall()

    @staticmethod
    def cari_data(keyword):
        sql = "SELECT id, nama, harga, stok, kategori FROM barang WHERE nama LIKE %s"
        val = (f"%{keyword}%",)
        mycursor.execute(sql, val)
        return mycursor.fetchall()
    



    @staticmethod
    def get_total_barang(): # menghitung total barang
        cursor = mydb.cursor()
        cursor.execute("SELECT COUNT(*) FROM barang")
        result = cursor.fetchone()
        return result[0]

    @staticmethod
    def get_stok_sedikit():
        cursor = mydb.cursor()
        # Menghitung barang yang stoknya kurang dari 5 dan akan di tampilkan 
        cursor.execute("SELECT COUNT(*) FROM barang WHERE stok < 5")
        result = cursor.fetchone()
        return result[0]
    
 