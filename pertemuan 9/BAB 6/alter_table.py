import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database = "my_oop_database"
)

mycursor = mydb.cursor()

mycursor.execute("ALTER TABLE user ADD COLUMN level VARCHAR(10)")