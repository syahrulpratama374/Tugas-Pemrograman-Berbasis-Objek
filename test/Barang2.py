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
    def insert_data(id_barang, nama, stok, harga, kategori):
        sql = "INSERT INTO barang (id, nama, stok, harga, kategori) VALUES (%s, %s, %s, %s, %s)"
        val = (id_barang, nama, stok, harga, kategori)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil ditambahkan...")

    def select_data_by_id(val1):
        sql = "SELECT id, nama, stok, harga, kategori FROM barang WHERE id = %s"
        val = (val1)
        mycursor.execute(sql, val)
        myresult = mycursor.fetchone()
        return myresult
    
    def update_data(val1,val2,val3,val4,val5):
        sql = "UPDATE barang SET nama = %s, stok=%s, harga = %s, kategori = %s WHERE id = %s"
        val = (val1,val2,val3,val4,val5)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil diupdate.")

    def delete_data(val1):
        sql = "DELETE FROM barang WHERE id = %s"
        val = (val1,)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil dihapus.")    
    

