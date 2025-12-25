import mysql.connector

# Koneksi ke database
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="my_oop_database"
)

mycursor = mydb.cursor()

# Membuat tabel kategori
mycursor.execute("""
CREATE TABLE kategori (
    id INT(11) PRIMARY KEY AUTO_INCREMENT,
    kategori VARCHAR(50)
)
""")