class mahasiswa:
    pass



class mahasiswa:
    def __init__(self):
        pass



mhs1 = mahasiswa()
mhs2 = mahasiswa()
mhs3 = mahasiswa()


class matakuliah:
    def __init__(self):
        pass

mk1 = matakuliah()
mk2 = matakuliah()
mk3 = matakuliah()



print(mhs1.__dict__)
print(mhs2.__dict__)
print(mhs3.__dict__)
print(mk1.__dict__)
print(mk2.__dict__)
print(mk3.__dict__)



class mahasiswa:
    def __init__(self,val):
        self.nama =val

mhs1 = mahasiswa('Alya')
mhs2 = mahasiswa('Agung')
mhs3 = mahasiswa('Anisa')



print(mhs1.__dict__)
print(mhs2.__dict__)
print(mhs3.__dict__)



class matakuliah:
    def __init__(self,val):
        self.nama =val

mk1 = matakuliah('dasar pemrograman')
mk2 = matakuliah('pemrograman objek')
mk3 = matakuliah('pemrograman web')

print(mk1.__dict__)
print(mk2.__dict__)
print(mk3.__dict__)



print(mhs1.nama)
print(mhs2.nama)
print(mhs3.nama)
print(mk1.nama)
print(mk2.nama)
print(mk3.nama)



class mahasiswa:
    def __init__(self, val1, val2):
        self.nama =val1
        self.prodi =val2

mhs1 = mahasiswa('Alya','informatika')
mhs2 = mahasiswa('Agung','elektro')
mhs3 = mahasiswa('Anisa','mesin')



print(mhs1.__dict__)
print(mhs2.__dict__)
print(mhs3.__dict__)



print('nama mahasiswa 1 :',mhs1.nama)
print('prodi mahasiswa 1 :',mhs1.prodi)

print('nama mahasiswa 2 :',mhs2.nama)
print('prodi mahasiswa 2 :',mhs2.prodi)

print('nama mahasiswa 3 :',mhs3.nama)
print('prodi mahasiswa 3 :',mhs3.prodi)



class matakuliah:
    def __init__(self, val1, val2):
        self.nama =val1
        self.sks =val2


mk1 = matakuliah ('dasar pemrograman ', 2)
mk2 = matakuliah ('pemrograman objek', 3)
mk3 = matakuliah ('pemrograman web ', 4)

print(mk1.__dict__)
print(mk2.__dict__)
print(mk3.__dict__)



print('matakuliah ', mk1.nama, 'memeiliki bobot', mk1.sks, 'sks')
print('matakuliah ', mk2.nama, 'memeiliki bobot', mk2.sks, 'sks')
print('matakuliah ', mk3.nama, 'memeiliki bobot', mk3.sks, 'sks')



# mhs4=mahasiswa()  #(eror karena mhs4 beum ditambahkan)




class mahasiswa:
    def __init__(self, val1='', val2=0):
        self.nama =val1
        self.prodi =val2

mhs4=mahasiswa()
mhs4.nama='Andi'
mhs4.prodi='Akuntansi'
print(mhs4.__dict__)





mhs5=mahasiswa()
mhs5.nama='Aldo'
print(mhs5.__dict__)


class mahasiswa:
    nim=0
    def __init__(self, val1='', val2=0):
        self.nama =val1
        self.prodi =val2

mhs6=mahasiswa()
mhs6.nama='Ajeng'
mhs6.nim=123
mhs6.prodi='keuangan'
print(mhs6.__dict__)




class mahasiswa:
    nim=0
    def __init__(self):
        self.nama =''
        self.prodi =''

    def set_atribut(self,val1='', val2=0):
        self.nama =val1
        self.prodi = val2

    def get_atribut(self):
        print("nama \t: ",self.nama,
              "\nnim \t: ",self.nim,
              "\nprodi \t: ",self.prodi)
        


mhs1 =mahasiswa()
mhs1.set_atribut('Alya','informatika')
mhs1.nim=111
print(mhs1.get_atribut())



mhs2 =mahasiswa()
mhs2.set_atribut('Agung','elektro')
print(mhs2.get_atribut())



mhs3 = mahasiswa()
print(mhs3.get_atribut())



mhs4 = mahasiswa()
mhs4.nama='anisa'
mhs4.alamat='kediri'
mhs4.nim=133
print(mhs4.__dict__)
print(mhs4.get_atribut())



print(hasattr(mhs1, 'nim'))
print(hasattr(mhs1, 'nama'))
print(hasattr(mhs1, 'prodi'))
print(hasattr(mhs1, 'alamat'))

print(hasattr(mhs4, 'nim'))
print(hasattr(mhs4, 'nama'))
print(hasattr(mhs4, 'prodi'))
print(hasattr(mhs4, 'alamat'))



class matakuliah:
    def __init__(self):
        self.nama =''
        self.sks =0

    def set_atribut(self,val1='', val2=0):
        self.nama =val1
        self.sks =val2

    def get_atribut(self):
        print ("nama \t:",self.nama,
               "\nsks \t:",self.sks)
        



mk1 = matakuliah()
mk1.set_atribut('dasar pemrograman','2')
print(mk1.get_atribut())



mk2 = matakuliah()
mk2.set_atribut('pemrograman objek')
print(mk2.get_atribut())



mk3 = matakuliah()
print(mk3.get_atribut())



mk4 = matakuliah()
mk4.nama='basis data'
mk4.sks=3
print(mk4.__dict__)
print(mk4.get_atribut())



print(hasattr(mk1, 'nama'))
print(hasattr(mk1, 'sks'))

print(hasattr(mk4, 'nama'))
print(hasattr(mk4, ''))
