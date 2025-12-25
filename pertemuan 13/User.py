import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="my_oop_database"
)

class User:
    def __init__(self, username=None, nama=None, password=None, level=None):
        self.db = mydb
        self.cursor = self.db.cursor(buffered=True)
        self.username = username  
        self.nama = nama          
        self.password = password  
        self.level = level        

    @staticmethod
    def login(username, password):
        cursor = mydb.cursor()
        sql = "SELECT level FROM user WHERE username = %s AND password = %s"
        val = (username, password)
        cursor.execute(sql, val)
        level = cursor.fetchone()
        cursor.close()
        return str(level[0]) if level else None

    def insert_data(self):
        sql = "INSERT INTO user (nama, username, password, level) VALUES (%s, %s, %s, %s)"
        self.cursor.execute(sql,(self.nama, self.username, self.password, self.level))
        self.db.commit()

    def update_data(self):
        sql = "UPDATE user SET nama=%s, password=%s, level=%s WHERE username=%s"
        self.cursor.execute(sql,(self.nama, self.password, self.level, self.username))
        self.db.commit()

    @staticmethod
    def delete_data(username):
        cursor = mydb.cursor()
        cursor.execute("DELETE FROM user WHERE username=%s",(username,))
        mydb.commit()

    @staticmethod
    def select_data_level():
        cursor = mydb.cursor()
        cursor.execute("SELECT DISTINCT level FROM user")
        return [r[0] for r in cursor.fetchall()]

    @staticmethod
    def get_data_by_username(username):
        cursor = mydb.cursor()
        cursor.execute("SELECT nama, username, password, level FROM user WHERE username=%s",(username,))
        return cursor.fetchone()

    @staticmethod
    def get_all_data():
        cursor = mydb.cursor()
        cursor.execute("SELECT nama, username,password, level FROM user")
        return cursor.fetchall()

    @staticmethod
    def search_data(keyword):
        cursor = mydb.cursor()
        sql = "SELECT nama, username, level FROM user WHERE nama LIKE %s OR username LIKE %s"
        val = ("%" + keyword + "%", "%" + keyword + "%")
        cursor.execute(sql,val)
        return cursor.fetchall()
    
    @staticmethod
    def search_data(keyword):
        cursor = mydb.cursor()
        sql = "SELECT nama, username, password, level FROM user WHERE nama LIKE %s OR username LIKE %s"
        val = ("%" + keyword + "%", "%" + keyword + "%")
        cursor.execute(sql,val)
        return cursor.fetchall()
    

    @staticmethod
    def get_total_user():
        cursor = mydb.cursor()
        cursor.execute("SELECT COUNT(*) FROM user")
        result = cursor.fetchone()
        return result[0]
    



    @staticmethod
    def cek_username(username):
        cursor = mydb.cursor()
        sql = "SELECT COUNT(*) FROM user WHERE username = %s"
        val = (username,)
        cursor.execute(sql, val)
        result = cursor.fetchone()
        # Jika hasil > 0, berarti username sudah ada
        if result[0] > 0:
            return True
        return False
    
    @staticmethod
    def search_data(keyword):
        cursor = mydb.cursor()
        sql = "SELECT nama, username, password, level FROM user WHERE nama LIKE %s OR username LIKE %s"
        val = ("%" + keyword + "%", "%" + keyword + "%")
        cursor.execute(sql,val)
        return cursor.fetchall()