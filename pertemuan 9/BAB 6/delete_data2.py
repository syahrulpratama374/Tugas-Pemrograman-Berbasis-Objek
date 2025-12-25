import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database = "my_oop_database"
)

mycursor = mydb.cursor()

sql = "DELET FROM user WHERE username = %s"
val = ("aldo",)

mycursor.execute(sql), val

mydb.commit()

print(mycursor.rowcount, "Data berhasil dihapus.")