import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database = "my_oop_database"
)

mycursor = mydb.cursor()

mycursor.execute("CREATE TABLE user (nama VARCHAR(55), username VARCHAR(55) PRIMARY KEY, password VARCHAR(55))")
