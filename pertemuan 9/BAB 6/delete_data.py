import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database = "my_oop_database"
)

mycursor = mydb.cursor()

sql = "DELET FROm user WHERE username = 'chacha'"

mycursor.execute(sql)

mydb.commit()

print(mycursor.rowcount, "Data berhasil dihapus.")