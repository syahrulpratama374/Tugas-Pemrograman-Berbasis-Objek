import mysql.connector

# Variabel Global untuk menyimpan ID User yang sedang login
# Nanti saat Login Berhasil (di file log.py), variabel ini harus diisi.
# Contoh di log.py: Pesanan.SESSION_ID_USER = id_user_dari_database
SESSION_ID_USER = None

class PesananModel:
    def __init__(self):
        # Konfigurasi database
        # Pastikan username, password, dan nama database sesuai dengan setting MySQL Anda
        self.config = {'host': 'localhost', 'user': 'root', 'password': '', 'database': 'laundry_uas'}

    def get_stok_pewangi(self, nama_pewangi):
        """Mengambil sisa stok pewangi tertentu dari database"""
        conn = None
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor()
            query = "SELECT STOK FROM pewangi WHERE NAMA_PEWANGI = %s"
            cursor.execute(query, (nama_pewangi,))
            result = cursor.fetchone()
            return result[0] if result else 0
        except Exception as e:
            print(f"Error get_stok_pewangi: {e}")
            return 0
        finally:
            if conn: conn.close()
    
    def potong_stok_pewangi(self, nama_pewangi):
        """Mengurangi stok pewangi sebanyak 1 unit saat pesanan dibuat"""
        conn = None
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor()
            query = "UPDATE pewangi SET STOK = STOK - 1 WHERE NAMA_PEWANGI = %s AND STOK > 0"
            cursor.execute(query, (nama_pewangi,))
            conn.commit()
        except Exception as e:
            print(f"Error potong_stok_pewangi: {e}")
        finally:
            if conn: conn.close()
    
    def hitung_rincian(self, nama_paket, berat, id_layanan, jarak, id_user):
        """
        Menghitung rincian biaya laundry termasuk subtotal, ongkir, dan diskon member.
        Mengembalikan dictionary berisi rincian biaya.
        """
        conn = None
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor(dictionary=True)

            # 1. Cek Harga Paket Laundry
            query_paket = "SELECT HARGA FROM paket WHERE NAMA_PAKET LIKE %s"
            cursor.execute(query_paket, (f"%{nama_paket.strip()}%",))
            paket_data = cursor.fetchone()
            harga_paket = paket_data['HARGA'] if paket_data else 0
            
            # 2. Cek Biaya Layanan (Antar Jemput / Drop Off)
            cursor.execute("SELECT PENGALI_JARAK, BIAYA_DASAR_KM FROM layanan WHERE ID_LAYANAN = %s", (id_layanan,))
            layanan = cursor.fetchone()

            # 3. Cek Status Member User untuk Diskon
            cursor.execute("SELECT status_member FROM users WHERE id_user = %s", (id_user,))
            user_data = cursor.fetchone()
            
            # Cek status case-insensitive (misal: 'Gold', 'gold', 'GOLD')
            is_gold = False
            if user_data:
                status = str(user_data['status_member']).lower()
                is_gold = (status == 'gold')

            # --- MULAI PERHITUNGAN ---
            val_berat = float(berat) if berat else 0
            val_jarak = float(jarak) if jarak else 0
            
            # Hitung Subtotal (Berat x Harga Paket)
            subtotal = int(val_berat * harga_paket)
            
            # Hitung Ongkir (Jarak x Biaya Dasar x Pengali Layanan)
            biaya_dasar = layanan['BIAYA_DASAR_KM'] if layanan else 0
            pengali = layanan['PENGALI_JARAK'] if layanan else 0
            ongkir = int((val_jarak * biaya_dasar) * pengali)
            
            # Hitung Total Sebelum Diskon
            total_awal = subtotal + ongkir
            
            # Hitung Diskon (10% jika member Gold)
            diskon = int(total_awal * 0.10) if is_gold else 0
            
            # Total Akhir
            total_akhir = total_awal - diskon

            return {
                "subtotal": subtotal, 
                "ongkir": ongkir, 
                "diskon": diskon, 
                "total": total_akhir,
                "is_gold": is_gold
            }
        except Exception as e:
            print(f"Error Hitung: {e}")
            return {"subtotal": 0, "ongkir": 0, "diskon": 0, "total": 0}
        finally:
            if conn: conn.close()

    def simpan_final(self, data):
        """
        Menyimpan data pesanan utama ke database.
        Melakukan insert ke tabel 'pesanan' dan 'detail_pesanan'.
        Mengembalikan ID Pesanan baru jika sukses.
        """
        conn = None
        # Validasi sesi login
        if SESSION_ID_USER is None:
            print("ERROR: SESSION_ID_USER Masih Kosong! Pastikan login berhasil.")
            return False

        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor()
            
            # 1. Insert ke Tabel PESANAN
            sql = """INSERT INTO pesanan (ID_USER, ID_LAYANAN, TGL_MASUK, TGL_SELESAI, 
                     JARAK_KM, ONGKIR, SUB_TOTAL, TOTAL_BIAYA, STATUS) 
                     VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"""
            
            val = (SESSION_ID_USER, data['id_layanan'], data['tgl_masuk'], data['tgl_selesai'], 
                   data['jarak'], data['ongkir'], data['subtotal'], data['total'], "Menunggu Validasi")
            cursor.execute(sql, val)
            id_pesanan_baru = cursor.lastrowid
            
            # 2. Update Stok Pewangi
            sql_stok = "UPDATE pewangi SET STOK = STOK - 1 WHERE NAMA_PEWANGI = %s AND STOK > 0"
            cursor.execute(sql_stok, (data['pewangi'],))
            
            # 3. Insert ke Tabel DETAIL_PESANAN
            # Mencari ID Paket berdasarkan nama paket yang dipilih
            cursor.execute("SELECT ID_PAKET FROM paket WHERE NAMA_PAKET LIKE %s", (f"%{data['paket']}%",))
            paket_res = cursor.fetchone()
            
            if paket_res:
                id_paket = paket_res[0]
                sql_detail = "INSERT INTO detail_pesanan (ID_PESANAN, ID_PAKET, KUANTITAS) VALUES (%s, %s, %s)"
                # Asumsi: kuantitas dihitung berdasarkan berat (kg)
                cursor.execute(sql_detail, (id_pesanan_baru, id_paket, data['berat']))

            conn.commit()
            return id_pesanan_baru
            
        except Exception as e:
            print(f"Error Simpan: {e}")
            if conn: conn.rollback()
            return False
        finally:
            if conn: conn.close()

    def simpan_pembayaran(self, id_pesanan, bukti_foto):
        """
        Menyimpan nama file bukti pembayaran ke tabel pembayaran.
        Dipanggil setelah upload file fisik berhasil.
        """
        conn = None
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor()
            sql = "INSERT INTO pembayaran (ID_PESANAN, BUKTI_FOTO) VALUES (%s, %s)"
            cursor.execute(sql, (id_pesanan, bukti_foto))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error Bukti: {e}")
            return False
        finally:
            if conn: conn.close()

    def get_tracking_pesanan(self, id_user):
        """
        Mengambil daftar pesanan yang sedang aktif (belum selesai).
        Digunakan untuk fitur Tracking Pesanan.
        """
        conn = None
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor(dictionary=True)
            # Filter: Ambil pesanan milik user ini yang statusnya BUKAN 'Selesai'
            query = "SELECT ID_PESANAN, TGL_MASUK, STATUS FROM pesanan WHERE ID_USER = %s AND LOWER(STATUS) != 'selesai' ORDER BY ID_PESANAN DESC"
            cursor.execute(query, (id_user,))
            return cursor.fetchall()
        except Exception as e:
            print(f"Error Tracking DB: {e}")
            return []
        finally:
            if conn: conn.close()

    def get_riwayat_selesai(self, id_user):
        """
        Mengambil daftar pesanan yang sudah selesai.
        Digunakan untuk fitur Riwayat Pesanan.
        """
        conn = None
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor(dictionary=True)
            # Filter: Ambil pesanan milik user ini yang statusnya ADALAH 'Selesai'
            # Menggunakan LEFT JOIN untuk mendapatkan nama layanan jika ada
            query = """
                SELECT p.ID_PESANAN, p.TGL_SELESAI, IFNULL(l.NAMA, 'Tanpa Layanan') AS NAMA, 
                p.TOTAL_BIAYA, p.STATUS 
                FROM pesanan p
                LEFT JOIN layanan l ON p.ID_LAYANAN = l.ID_LAYANAN
                WHERE p.ID_USER = %s AND LOWER(p.STATUS) = 'selesai'
                ORDER BY p.ID_PESANAN DESC
            """
            cursor.execute(query, (id_user,))
            return cursor.fetchall()
        except Exception as e:
            print(f"Error Riwayat DB: {e}")
            return []
        finally:
            if conn: conn.close()

    def upgrade_ke_gold(self, id_user):
        """
        Mengupgrade status user menjadi 'Gold'.
        Biasanya dipanggil setelah pembayaran membership dikonfirmasi.
        """
        conn = None
        try:
            conn = mysql.connector.connect(**self.config)
            cursor = conn.cursor()
            cursor.execute("UPDATE users SET status_member = 'Gold' WHERE id_user = %s", (id_user,))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error Upgrade Gold: {e}")
            return False
        finally:
            if conn: conn.close()