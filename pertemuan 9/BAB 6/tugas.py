import mysql.connector

def koneksi():
    return mysql.connector.connect(
        host="localhost",
        user="root",      
        password="",          
        database="my_oop_database"
    )

def registrasi():
    print("\n# MENU REGISTRASI #")
    nama = input("Masukkan nama: ")
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")
    level = input("Masukkan level: ")

    db = koneksi()
    cursor = db.cursor()

    try:
        sql = "INSERT INTO user (nama, username, password, level) VALUES (%s, %s, %s, %s)"
        val = (nama, username, password, level)
        cursor.execute(sql, val)
        db.commit()
        print("Registrasi berhasil Silakan login.\n")
        login()
    except mysql.connector.Error as err:
        print(f"kesalahan: {err}")
    finally:
        cursor.close()
        db.close()

def login():
    print("\n=== MENU LOGIN ===")
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")

    db = koneksi()
    cursor = db.cursor()

    sql = "SELECT * FROM user WHERE username = %s AND password = %s"
    val = (username, password)
    cursor.execute(sql, val)
    result = cursor.fetchone()

    if result:
        print(f"Login berhasil! Selamat datang, {result[0]} ({result[3]})\n")
    else:
        print("Username / password salah.\n")

    cursor.close()
    db.close()

def main():
    while True:
        print("=== MENU UTAMA ===")
        print("1. Registrasi")
        print("2. Login")
        print("3. Keluar")

        pilihan = input("Pilih menu (1/2/3): ")

        if pilihan == "1":
            registrasi()
        elif pilihan == "2":
            login()
        elif pilihan == "3":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid!\n")

main()
