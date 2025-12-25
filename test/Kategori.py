import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="my_oop_database"
)

mycursor = mydb.cursor()

class Kategori:
    
    def __init__(self):
        self
    
    def select_data():
        sql = "SELECT kategori FROM kategori"
        mycursor.execute(sql)
        myresult = mycursor.fetchall()
        data = []
        for x in myresult:
            data.append(str(x).replace("(", "")
                                .replace("'", "")
                                .replace(",", "")
                                .replace(")", ""))  # hapus karakter object
            print(x)
        return data

    def insert_data(self, val1):
        sql = "INSERT INTO kategori (kategori) VALUES (%s)"
        val = (val1,)
        mycursor.execute(sql, val)
        mydb.commit()
        print(mycursor.rowcount, "Data berhasil ditambahkan.")

if __name__ == "__main__":
    kategori = Kategori()
    kategori.select_data()