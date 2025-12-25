import mysql.connector

# Konfigurasi Koneksi Database (HARUS ADA DI SINI LAGI)
try:
    # Menggunakan konfigurasi yang sama seperti koneksi.py
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="laundry_uas" 
    )
except mysql.connector.Error as err:
    print(f"FATAL: Gagal koneksi database di User.py: {err}")
    mydb = None 

class User:
    
    # Fungsi login tetap statis dan langsung terhubung
    @staticmethod
    def login(username, password):
        if mydb is None: return None
        cursor = mydb.cursor(buffered=True)
        # PERUBAHAN: Menggunakan kolom ROLE
        sql = "SELECT ROLE FROM USERS WHERE USERNAME = %s AND PASSWORD = %s"
        val = (username, password)
        cursor.execute(sql, val)
        role = cursor.fetchone()
        cursor.close()
        return str(role[0]) if role else None

    # --- FUNGSI CRUD UNTUK KELOLA PENGGUNA (Static Methods) ---

    @staticmethod
    def get_regular_users():
        """Mengambil semua user yang peran (ROLE)nya 'User'"""
        if mydb is None: return []
        cursor = mydb.cursor()
        # PERUBAHAN: Mengambil STATUS_MEMBER dan memfilter ROLE='User'
        sql = "SELECT USERNAME, NAMA_LENGKAP, STATUS_MEMBER FROM USERS WHERE ROLE = 'User'"
        cursor.execute(sql)
        data = cursor.fetchall()
        cursor.close()
        return data

    @staticmethod
    def search_regular_users(keyword):
        """Mencari user biasa (ROLE='User') berdasarkan nama/username"""
        if mydb is None: return []
        cursor = mydb.cursor()
        # PERUBAHAN: Mengambil STATUS_MEMBER dan memfilter ROLE='User'
        sql = "SELECT USERNAME, NAMA_LENGKAP, STATUS_MEMBER FROM USERS WHERE ROLE = 'User' AND (NAMA_LENGKAP LIKE %s OR USERNAME LIKE %s)"
        val = ("%" + keyword + "%", "%" + keyword + "%")
        cursor.execute(sql, val)
        data = cursor.fetchall()
        cursor.close()
        return data

    @staticmethod
    def upgrade_member_status(username, new_status):
        """Mengubah status member (Reguler -> Gold)"""
        if mydb is None: return False
        cursor = mydb.cursor()
        # PERUBAHAN: Mengubah kolom STATUS_MEMBER menjadi string status baru
        sql = "UPDATE USERS SET STATUS_MEMBER = %s WHERE USERNAME = %s"
        cursor.execute(sql, (new_status, username))
        mydb.commit()
        cursor.close()
        return True

# Di User.py (Ganti fungsi delete_user_full)
# ...

    @staticmethod
    def delete_user_full(username):
        """Menghapus user beserta data transaksi terkait (PESANAN, DETAIL_PESANAN, PEMBAYARAN)"""
        if mydb is None: return False
        cursor = mydb.cursor()
        
        try:
            # 1. Ambil ID_USER
            cursor.execute("SELECT ID_USER FROM USERS WHERE USERNAME = %s", (username,))
            id_user_tuple = cursor.fetchone()
            if not id_user_tuple: return False
            id_user = id_user_tuple[0]
            
            # 2. Ambil semua ID_PESANAN yang dimiliki user ini
            cursor.execute("SELECT ID_PESANAN FROM PESANAN WHERE ID_USER = %s", (id_user,))
            pesanan_ids = cursor.fetchall()
            
            # Jika ada pesanan:
            if pesanan_ids:
                # Flattern list of tuples menjadi list of integers: ( (1,), (2,) ) -> [1, 2]
                list_pesanan_id = [str(pid[0]) for pid in pesanan_ids]
                pesanan_id_str = ",".join(list_pesanan_id) # Membuat string "1,2,3" untuk query IN
                
                # 3. Hapus relasi terluar (PEMBAYARAN)
                cursor.execute(f"DELETE FROM PEMBAYARAN WHERE ID_PESANAN IN ({pesanan_id_str})")
                
                # 4. Hapus relasi detil (DETAIL_PESANAN)
                cursor.execute(f"DELETE FROM DETAIL_PESANAN WHERE ID_PESANAN IN ({pesanan_id_str})")
                
                # 5. Hapus pesanan itu sendiri
                cursor.execute("DELETE FROM PESANAN WHERE ID_USER=%s", (id_user,))

            # 6. Hapus user
            cursor.execute("DELETE FROM USERS WHERE ID_USER=%s", (id_user,))
            
            mydb.commit()
            return True
            
        except Exception as e:
            mydb.rollback() # Rollback jika terjadi kegagalan
            print(f"Error delete user full: {e}")
            return False
        finally:
            cursor.close()

import mysql.connector

# Konfigurasi Koneksi Database (HARUS ADA DI SINI LAGI)
try:
    # Menggunakan konfigurasi yang sama seperti koneksi.py
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="laundry_uas" 
    )
except mysql.connector.Error as err:
    print(f"FATAL: Gagal koneksi database di User.py: {err}")
    mydb = None 

class User:
    
    @staticmethod
    @staticmethod
    def register(username, password, nama_lengkap, role):
        if mydb is None: return False
        cursor = mydb.cursor()
        
        # LOGIKA OTOMATIS: 
        # Jika pendaftar adalah Admin -> Status Admin
        # Jika pendaftar adalah User -> Status Silver
        if role == "Admin":
            status_member = "Admin"
        else:
            status_member = "Silver"
        
        try:
            # Sesuaikan query dengan kolom di database Anda (Pastikan ada STATUS_MEMBER)
            sql = "INSERT INTO USERS (USERNAME, PASSWORD, NAMA_LENGKAP, ROLE, STATUS_MEMBER) VALUES (%s, %s, %s, %s, %s)"
            val = (username, password, nama_lengkap, role, status_member)
            cursor.execute(sql, val)
            mydb.commit()
            return True
        except mysql.connector.Error as err:
            print(f"Error Register: {err}")
            return False
        finally:
            cursor.close()

    # Fungsi login tetap statis dan langsung terhubung
    @staticmethod
    def login(username, password):
        if mydb is None: 
            return None
            
        try:
            cursor = mydb.cursor(buffered=True)
            # PERUBAHAN UTAMA: Ambil ROLE dan ID_USER agar bisa sinkron ke tabel pesanan
            sql = "SELECT ROLE, ID_USER FROM USERS WHERE USERNAME = %s AND PASSWORD = %s"
            val = (username, password)
            cursor.execute(sql, val)
            
            # result akan berisi tuple, contoh: ('User', 5) atau ('Admin', 1)
            result = cursor.fetchone() 
            cursor.close()
            
            # Kembalikan seluruh tuple (role dan id) agar bisa ditangkap oleh login.py
            return result if result else None
            
        except Exception as e:
            print(f"Error Database di User.py: {e}")
            return None

    # --- FUNGSI CRUD UNTUK KELOLA PENGGUNA (Static Methods) ---

    @staticmethod
    def get_regular_users():
        """Mengambil semua user yang peran (ROLE)nya 'User'"""
        if mydb is None: return []
        cursor = mydb.cursor()
        # PERUBAHAN: Mengambil STATUS_MEMBER dan memfilter ROLE='User'
        sql = "SELECT USERNAME, NAMA_LENGKAP, STATUS_MEMBER FROM USERS WHERE ROLE = 'User'"
        cursor.execute(sql)
        data = cursor.fetchall()
        cursor.close()
        return data

    @staticmethod
    def search_regular_users(keyword):
        """Mencari user biasa (ROLE='User') berdasarkan nama/username"""
        if mydb is None: return []
        cursor = mydb.cursor()
        # PERUBAHAN: Mengambil STATUS_MEMBER dan memfilter ROLE='User'
        sql = "SELECT USERNAME, NAMA_LENGKAP, STATUS_MEMBER FROM USERS WHERE ROLE = 'User' AND (NAMA_LENGKAP LIKE %s OR USERNAME LIKE %s)"
        val = ("%" + keyword + "%", "%" + keyword + "%")
        cursor.execute(sql, val)
        data = cursor.fetchall()
        cursor.close()
        return data

    @staticmethod
    def upgrade_member_status(username, new_status):
        """Mengubah status member (Reguler -> Gold)"""
        if mydb is None: return False
        cursor = mydb.cursor()
        # PERUBAHAN: Mengubah kolom STATUS_MEMBER menjadi string status baru
        sql = "UPDATE USERS SET STATUS_MEMBER = %s WHERE USERNAME = %s"
        cursor.execute(sql, (new_status, username))
        mydb.commit()
        cursor.close()
        return True

    @staticmethod
    def delete_user_full(username):
        """Menghapus user beserta data transaksi terkait (PESANAN, DETAIL_PESANAN, PEMBAYARAN)"""
        if mydb is None: return False
        cursor = mydb.cursor()
        
        try:
            # 1. Ambil ID_USER
            cursor.execute("SELECT ID_USER FROM USERS WHERE USERNAME = %s", (username,))
            id_user_tuple = cursor.fetchone()
            if not id_user_tuple: return False
            id_user = id_user_tuple[0]
            
            # 2. Ambil semua ID_PESANAN yang dimiliki user ini
            cursor.execute("SELECT ID_PESANAN FROM PESANAN WHERE ID_USER = %s", (id_user,))
            pesanan_ids = cursor.fetchall()
            
            # Jika ada pesanan:
            if pesanan_ids:
                # Flattern list of tuples menjadi list of integers: ( (1,), (2,) ) -> [1, 2]
                list_pesanan_id = [str(pid[0]) for pid in pesanan_ids]
                pesanan_id_str = ",".join(list_pesanan_id) # Membuat string "1,2,3" untuk query IN
                
                # 3. Hapus relasi terluar (PEMBAYARAN)
                cursor.execute(f"DELETE FROM PEMBAYARAN WHERE ID_PESANAN IN ({pesanan_id_str})")
                
                # 4. Hapus relasi detil (DETAIL_PESANAN)
                cursor.execute(f"DELETE FROM DETAIL_PESANAN WHERE ID_PESANAN IN ({pesanan_id_str})")
                
                # 5. Hapus pesanan itu sendiri
                cursor.execute("DELETE FROM PESANAN WHERE ID_USER=%s", (id_user,))

            # 6. Hapus user
            cursor.execute("DELETE FROM USERS WHERE ID_USER=%s", (id_user,))
            
            mydb.commit()
            return True
            
        except Exception as e:
            mydb.rollback() # Rollback jika terjadi kegagalan
            print(f"Error delete user full: {e}")
            return False
        finally:
            cursor.close()
