class kendaraan:
    def __init__(self, merek, warna, tahun):
        self.merek = merek
        self.warna = warna
        self.tahun = tahun

    def tampilkan(self):
        print("kendaraan")
        print("merek mobil : ", self.merek)
        print("warna mobil : ", self.warna)
        print("tahun mobil : ", self.tahun)

class mobilpribadi(kendaraan):
    def __init__(self, merek, warna, jenis):
        self.merek = merek
        self.warna = warna
        self.jenis = jenis

    def tampilkan(self):
        print("kendaraan pribadi")
        print("merek mobil : ", self.merek)
        print("warna mobil : ", self.warna)
        print("jenis mobil : ", self.jenis)

class mobilniaga(kendaraan):
    def __init__(self, merek, warna, kapasitas):
        self.merek = merek
        self.warna = warna
        self.kapasitas = kapasitas


    def tampilkan(self):
        print("mobil niaga")
        print("merek mobil : ", self.merek)
        print("warna mobil : ", self.warna)
        print("kapasitas mobil : ", self.kapasitas)

mob1 = kendaraan('toyota','merah','2024')
print(mob1.__dict__)
mob2 = mobilpribadi('toyota','merah','harian')
print(mob2.__dict__)
mob3 = mobilniaga('toyota','merah','4')
print(mob3.__dict__)
print("=========================================================")
mob1.tampilkan()
mob2.tampilkan()
mob3.tampilkan()





