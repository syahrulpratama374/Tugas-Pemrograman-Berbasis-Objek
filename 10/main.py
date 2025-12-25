from user import user
from barang import barang

def greeting():
    print("="*40)
    print("SELAMAT DATANG DI APLIKASI KASIR APOTEK")
    print("="*40)

def menu_admin():
    print(">> Menu Admin")
    print("1) Lihat data user \n2) Tambah data user \3) Edit data user \n4) Delete data user \n5) Logout")

def menu_kasir():
    print(">> Menu Kasir")
    print("1) Lihat data barang \n2) Tambah data barang \3) Edit data barang \n4) Delete data barang \n5) Logout")
    
def login():
    print("\nsilahkan masukkan username dan password ")
    usernamelogin=input("username : ")
    passwordlogin=input("password : ")
    level_login=usr.login(usernamelogin, passwordlogin)
    return level_login

usr = user
brg = barang
greeting()

try:
    level_login=login()

    menu_berlanjut=True
    while(menu_berlanjut):
        if(level_login=="admin"):
            menu_admin()
            menu=int(input("masukkan menu yang anda inginkan: "))
            if(menu==1):
                usr