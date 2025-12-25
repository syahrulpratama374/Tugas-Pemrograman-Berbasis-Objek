import mysql.connector

# Koneksi ke database
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="my_oop_database"
)

mycursor = mydb.cursor()

# Query untuk insert data ke tabel kategori
sql = "INSERT INTO kategori (kategori) VALUES (%s)"
val = [
    ("Obat Bebas",),
    ("Obat Bebas Terbatas",),
    ("Obat Keras",)
]

# Eksekusi dan commit
mycursor.executemany(sql, val)
mydb.commit()

print(mycursor.rowcount, "record inserted.")
