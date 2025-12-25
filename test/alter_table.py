import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="my_oop_database"
)

mycursor = mydb.cursor()

# Menambahkan kolom 'kategori' ke tabel 'barang'
mycursor.execute("ALTER TABLE barang ADD COLUMN kategori VARCHAR(50)")

print("Kolom 'kategori' berhasil ditambahkan ke tabel 'barang'.")
