import mysql.connector

def get_koneksi():
    return mysql.connector.connect(
        host="localhost",
        user="root", 
        password="",
        database="laundry_uas"  
    )

if __name__ == "__main__":
    try:
        tes = get_koneksi()
        print(" Mantap! Koneksi ke 'uas_pbo' berhasi.")
    except Exception as e:
        print(f" Gagal: {e}")