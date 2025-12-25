class Kucing():
    warna = 'Kuning'
    def bersuara(self):
        return 'Meow'
    
class Sapi():
    warna = 'Putih'
    def bersuara(self):
        return 'Mooo'
    

kiwi = Kucing()
print(kiwi.warna)
print(kiwi.bersuara())

api = Sapi()
print(api.warna)
print(api.bersuara())




class Mamalia:
    ekor = 'Ada/Tidak ada'
    def bergerak(self):
        return 'Berjalan/berenang'
    
class Kucing(Mamalia):
    ekor = 'Ada'
    def bergerak(self):
        return 'Berjalan'
    
class British(Kucing):
    pass
kiwi = British()
print(kiwi.ekor)
print(kiwi.bergerak())






class British:
    warna = "Kuning"
    berat = True
    def sifat(self):
        return "Lincah"
    
class Reddoll:
    warna = "Putih"
    tinggi = True
    def sifat(self):
        return "Tenang"
    


class Campuran(British, Reddoll):
    pass


kiwi = Campuran()
print(kiwi.warna)
print(kiwi.berat)
print(kiwi.tinggi)
print(kiwi.sifat())






class British:
    warna = "Kuning"
    berat = True
    def sifat(self):
        return "Lincah"
    
class Reddoll:
    warna = "Putih"
    tinggi = True
    def sifat(self):
        return "Tenang"
    
class Campuran(Reddoll, British):
    pass




kiwi = Campuran()
print(kiwi.warna)
print(kiwi.berat)
print(kiwi.tinggi)
print(kiwi.sifat())





class Mamalia:
    def berpindah(self):
        return('Berjalan/berenang')
    
    def bergerak(self):
        self.berpindah()

class Kucing(Mamalia):
    def bergerak(self):
        return ('Berjalan')
    

mama1 = Mamalia()
kucing = Kucing()

mama1.bergerak()
kucing.bergerak()
kucing.berpindah()


