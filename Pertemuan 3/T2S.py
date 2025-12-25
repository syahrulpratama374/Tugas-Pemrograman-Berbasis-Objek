
try:
    daftar = ["apel", "jeruk", "mangga"]
    indeks = int(input("Masukkan indeks list (0-2): "))
    print("Hasil:", daftar[indeks])
except IndexError:
    print("Terjadi IndexError: Indeks list di luar jangkauan.")
except ValueError:
    print("Terjadi ValueError: Input indeks harus berupa angka.")
finally:
    print("Selesai uji IndexError\n")

# 2. TypeError
try:
    angka = int(input("Masukkan sebuah angka: "))
    teks = input("Masukkan sebuah teks: ")
    hasil = angka - teks   # operasi salah tipe
    print("Hasil:", hasil)
except TypeError:
    print("Terjadi TypeError: Operasi tidak valid antara string dan angka.")
finally:
    print("Selesai uji TypeError\n")

# 3. ValueError
try:
    angka = int(input("Masukkan sebuah angka (contoh: 123): "))
    print("Input valid:", angka)
except ValueError:
    print("Terjadi ValueError: Input harus berupa angka, bukan huruf atau simbol.")
finally:
    print("Selesai uji ValueError\n")
