
try:
    data = input("Masukkan sesuatu (huruf/angka): ")

    if data.isdigit():
        print(f" Input berupa angka: {int(data)}")
    elif data.isalpha():
        print(f" Input berupa huruf: {data}")
    else:
        raise ValueError("Input bukan huruf atau angka!")

except ValueError as ve:
    print(f" Error: {ve}")
except TypeError:
    print(" Error: Tipe data salah.")
except Exception as e:
    print(f" Error tak terduga: {e}")
finally:
    print(" Program selesai")
