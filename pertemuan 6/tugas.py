# =================================================
# BAGIAN 1: DEFINISI KELAS-KELAS
# =================================================

class Produk:
    # PERBAIKAN: Menggunakan __init__ (dua underscore)
    def __init__(self, merek, model, harga):
        self.merek = merek
        self.model = model
        self.harga = harga
    
    def tampilkan(self):
        # Menggunakan f-string untuk output yang lebih rapi
        print(f"Merek \t: {self.merek}")
        print(f"Model \t: {self.model}")
        print(f"Harga \t: Rp{self.harga:,}") # Menambahkan format ribuan

class Android(Produk):
    def __init__(self, merek, model, harga, versiA):
        super().__init__(merek, model, harga)
        self.versiA = versiA

    def tampilkan(self):
        print('\n=== SmartPhone Android ===')
        super().tampilkan()
        print(f"Versi Android \t: {self.versiA}")

class Iphone(Produk):
    def __init__(self, merek, model, harga, versiI):
        super().__init__(merek, model, harga)
        self.versiI = versiI

    def tampilkan(self):
        print('\n=== iPhone ===')
        super().tampilkan()
        print(f"Versi iOS \t: {self.versiI}")

# Menggabungkan Kelas Kelola dan Belanja menjadi satu agar lebih efisien
class Toko:
    def __init__(self):
        self.daftar_produk = []
        self.keranjang = []

    # --- Metode untuk Kelola Produk ---
    def tambah_produk(self):
        print("\n--- Tambah Produk Baru ---")
        jenis = input('Masukkan jenis smartphone (Android/Iphone): ').strip().lower()
        merek = input('Masukkan merek smartphone: ')
        model = input('Masukkan model smartphone: ')
        harga = int(input('Masukkan harga smartphone: '))

        if jenis == 'android':
            versi = input('Masukkan versi Android: ')
            hp = Android(merek, model, harga, versi)
        elif jenis == 'iphone':
            versi = input('Masukkan versi iOS: ')
            hp = Iphone(merek, model, harga, versi)
        else:
            print("❌ Jenis tidak dikenal. Produk tidak ditambahkan.")
            return

        self.daftar_produk.append(hp)
        print("✅ Produk berhasil ditambahkan!\n")

    def tampilkan_semua_produk(self):
        if not self.daftar_produk:
            print("❌ Belum ada produk.")
            return False
        else:
            print("\n=== DAFTAR PRODUK ===")
            for i, p in enumerate(self.daftar_produk, start=1):
                print(f"\n--- Produk #{i} ---")
                p.tampilkan()
            return True

    # --- Metode untuk Kelola Belanja ---
    def tambah_ke_keranjang(self):
        if not self.tampilkan_semua_produk():
            return
        
        try:
            pilihan = int(input("\nPilih nomor produk untuk dimasukkan ke keranjang: "))
            if 1 <= pilihan <= len(self.daftar_produk):
                produk = self.daftar_produk[pilihan - 1]
                self.keranjang.append(produk)
                print(f"🛒 '{produk.merek} {produk.model}' telah ditambahkan ke keranjang!\n")
            else:
                print("❌ Pilihan tidak valid.")
        except ValueError:
            print("❌ Input salah, harap masukkan angka.")

    def tampilkan_keranjang(self):
        if not self.keranjang:
            print("Keranjang masih kosong.")
            return False
        
        print("\n=== ISI KERANJANG ===")
        for i, p in enumerate(self.keranjang, start=1):
            print(f"\n--- Produk di Keranjang #{i} ---")
            p.tampilkan()
        return True

    def edit_keranjang(self):
        if not self.tampilkan_keranjang():
            return
        
        try:
            hapus = int(input("Masukkan nomor produk yang ingin dihapus: "))
            if 1 <= hapus <= len(self.keranjang):
                barang = self.keranjang.pop(hapus - 1)
                print(f"🗑 '{barang.merek} {barang.model}' telah dihapus dari keranjang.")
            else:
                print("❌ Nomor produk tidak valid.")
        except ValueError:
            print("❌ Input salah, harap masukkan angka.")

    def total_belanja(self):
        if not self.keranjang:
            print("Keranjang kosong.")
            return
        self.tampilkan_keranjang()
        total = sum(p.harga for p in self.keranjang)
        print("---------------------------------")
        print(f"💰 Total Belanja Anda: Rp{total:,}")

# =================================================
# BAGIAN 2: PROGRAM UTAMA
# =================================================
def main():
    toko = Toko()

    # Data awal produk
    toko.daftar_produk = [
        Android("Samsung", "Galaxy S24", 15000000, "Android 14"),
        Android("Xiaomi", "Redmi Note 13", 3500000, "Android 13"),
        Iphone("Apple", "iPhone 15", 20000000, "iOS 18")
    ]

    while True:
        print("""
=============================
        MENU UTAMA
=============================
1. Kelola Produk
2. Kelola Belanja
3. Keluar
=============================
""")
        pilih = input("Pilih menu: ")

        if pilih == '1':
            while True:
                print("""
--- Kelola Produk ---
1. Lihat Produk
2. Tambah Produk
3. Kembali
""")
                sub = input("Pilih: ")
                if sub == '1':
                    toko.tampilkan_semua_produk()
                elif sub == '2':
                    toko.tambah_produk()
                elif sub == '3':
                    break
                else:
                    print("Pilihan tidak valid.\n")

        elif pilih == '2':
            while True:
                print("""
--- Kelola Belanja ---
1. Tambah ke Keranjang
2. Lihat Keranjang
3. Hapus dari Keranjang
4. Total Belanja
5. Kembali
""")
                sub = input("Pilih: ")
                if sub == '1':
                    toko.tambah_ke_keranjang()
                elif sub == '2':
                    toko.tampilkan_keranjang()
                elif sub == '3':
                    toko.edit_keranjang()
                elif sub == '4':
                    toko.total_belanja()
                elif sub == '5':
                    break
                else:
                    print("Pilihan tidak valid.\n")

        elif pilih == '3':
            print("Terima kasih telah menggunakan program ini! 😊")
            break
        else:
            print("Pilihan tidak valid.\n")

main()