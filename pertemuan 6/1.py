# ==== BAGIAN 1: DEFINISI KELAS (Inti dari program OOP) ====

class Produk:
    """Kelas Induk untuk semua produk smartphone."""
    def __init__(self, merek, model, harga):
        self.merek = merek
        self.model = model
        self.harga = harga
    
    def tampilkan(self):
        # Method ini mengembalikan string, bukan langsung print
        return f"({self.merek} {self.model} - Rp{self.harga:,})"

class Android(Produk):
    """Kelas Anak untuk smartphone Android."""
    def __init__(self, merek, model, harga, versiA):
        super().__init__(merek, model, harga)
        self.versiA = versiA

class Iphone(Produk):
    """Kelas Anak untuk smartphone iPhone."""
    def __init__(self, merek, model, harga, versiI):
        super().__init__(merek, model, harga)
        self.versiI = versiI

# ==== BAGIAN 2: PROSES UTAMA (Tanpa Menu) ====

# 1. Membuat beberapa objek produk sebagai "stok" toko kita
produk1 = Android("Samsung", "Galaxy S24", 15000000, "Android 14")
produk2 = Android("Xiaomi", "Redmi Note 13", 3500000, "Android 13")
produk3 = Iphone("Apple", "iPhone 15", 20000000, "iOS 18")

# Masukkan semua produk ke dalam sebuah list "inventaris"
inventaris_toko = [produk1, produk2, produk3]

# 2. Simulasi proses belanja
print("--- Memulai Simulasi Belanja ---")
keranjang_belanja = []

# Menambahkan produk dari inventaris ke keranjang
print("Menambahkan Samsung ke keranjang...")
keranjang_belanja.append(inventaris_toko[0]) # Menambah produk pertama (Samsung)

print("Menambahkan iPhone ke keranjang...")
keranjang_belanja.append(inventaris_toko[2]) # Menambah produk ketiga (iPhone)

# 3. Menampilkan isi keranjang
print("\n=== Isi Keranjang Saat Ini ===")
for produk in keranjang_belanja:
    # Memanggil method .tampilkan() dari setiap objek di keranjang
    print(produk.tampilkan()) 

# 4. Menghitung dan menampilkan total belanja
print("\n--- Menghitung Total ---")
total_harga = sum(produk.harga for produk in keranjang_belanja)
print(f"💰 Total Belanja Anda: Rp{total_harga:,}")