import mysql.connector

mydb = mysql.connecotr.connect(
    host="localhost",
    user="root",
    password="",
    database="my_oop_database"
)
mycursor = mydb.cursor()

class user:
    def __init__(self):
        self


    def login(val1, val2):
        sql = "select level from user where username = %s and password = %s"
        val = (val1, val2)
        mycursor.execute(sql,val)
        level = mycursor.fetchone()
        return str(level[0])
    
    def select_data():
        sql = "select * from user"
        mycursor.execute(sql)
        myresult = mycursor.fechall()
        for x in myresult:
            print(x)

    def insert_data(val1, val2, val3, val4):
        sql = "insert into user (nama, username, password, level) values (%s, %s, %s, %s)"
        val = (val1, val2, val3, val4)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "data berhasil ditambahkan...")  

    def update_data(val1, val2, val3, val4):
        sql = "update user set nama= %s, password= %s, level = %s where username = %s"
        val = (val1, val2, val3, val4)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcounnt, 'data berhasil diupdate.')

    def delete_data(val1):
        sql = "delete from user where username = %s"
        value=(val1,)
        mycursor.execute(sql, value)
        mydb.commit()
        print(mycursor.rowcounnt, 'data berhasil dihapus.')