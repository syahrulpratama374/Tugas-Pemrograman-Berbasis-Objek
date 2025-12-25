class kendaraan:
    def __init__(self):
        self.merek = ''
        self.warna = ''
        self.tahun = ''

    def set_atribut(self, merek, warna, tahun):
        self.merek = merek
        self.warna = warna
        self.tahun = tahun

    def tampilkan(self):
        print("kendaraan")
        print("merek mobil : ", self.merek)
        print("warna mobil : ", self.warna)
        print("tahun mobil : ", self.tahun)
        print("====================================")

class mobilpribadi(kendaraan):
    def __init__(self):
        self.merek = ''
        self.warna = ''
        self.jenis = ''

    def set_atribut(self, merek, warna, jenis):
        self.merek = merek
        self.warna = warna
        self.jenis = jenis

    def tampilkan(self):
        print("kendaraan pribadi")
        print("merek mobil : ", self.merek)
        print("warna mobil : ", self.warna)
        print("jenis mobil : ", self.jenis)
        print("====================================")
        

class mobilniaga(kendaraan):
    def __init__(self):
        self.merek = ''
        self.warna = ''
        self.kapasitas = ''

    def set_atribut(self, merek, warna, kapasitas):
        self.merek = merek
        self.warna = warna
        self.kapasitas = kapasitas

    def tampilkan(self):
        print("mobil niaga")
        print("merek mobil     : ", self.merek)
        print("warna mobil     : ", self.warna)
        print("kapasitas mobil : ", self.kapasitas)

mob1 = kendaraan()
mob1.set_atribut('toyota','merah','2024')
mob2 = mobilpribadi()
mob2.set_atribut('honda','biru','mpv')
mob3 = mobilniaga()
mob3.set_atribut('nissan','putih','4')

mob1.tampilkan()
mob2.tampilkan()
mob3.tampilkan()

print("====================================")
print(hasattr(mob1, 'warna'))
print(hasattr(mob2, 'honda'))
print(hasattr(mob2, 'jenis'))
print(hasattr(mob3, '5'))







