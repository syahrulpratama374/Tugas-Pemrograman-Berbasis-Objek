import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database = "my_oop_database"
)

mycursor = mydb.cursor()

mycursor.execute("CREATE TABLE barang (id INT PRIMARY KEY AUTO_INCREMENT, nama VARCHAR(55), stok INT, harga INT)")