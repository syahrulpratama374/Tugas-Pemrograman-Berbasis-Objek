class Hewan:
    pass

class Invertebrata(Hewan):
    pass

class Molusca(Invertebrata):
    pass





class Hewan:
    pass

class Vertebrata(Hewan):
    pass

class Mamalia(Vertebrata):
    pass

class Kucing(Mamalia):
    pass





print('Apakah',Kucing,'subclass dari',Mamalia,'?',issubclass(Kucing,Mamalia))
print('Apakah',Kucing,'subclass dari',Invertebrata,'?',issubclass(Kucing,Vertebrata))
print('Apakah',Kucing,'subclass dari',Hewan,'?',issubclass(Kucing,Invertebrata))





Kucing = Kucing()
Mamalia = Mamalia()
vertebrata = Vertebrata()
invertebrata = Invertebrata()





#print('Apakah',Kucing,'instance dari',Kucing,'?',isinstance(Kucing,Mamalia))
#print('Apakah',Kucing,'instance dari',vertebrata,'?',isinstance(Kucing,vertebrata))
#print('Apakah',Kucing,'instance dari',invertebrata,'?',isinstance(Kucing,invertebrata))





class Mamalia:
    def __init__(self, nama):
        self.nama = nama
    
    def __str__(self):
        return "Nama:" + self.nama + "."


class Kucing(Mamalia):
    def __init__(self, nama):
        Mamalia.__init__(self, nama)


obj1 = Kucing("Kiwi")
print(obj1)





class Mamalia:
    def __init__(self, nama):
        self.nama = nama

    def __str__(self):
        return "Nama:" + self.nama + "."
    
class Kucing(Mamalia):
    def __init__(self,nama):
        super().__init__(nama)

obj2 = Kucing("Berry")
print(obj2)







class Mamalia:
    paruparu = True

class Kucing(Mamalia):
    kaki = 4

obj = Kucing()

print(obj.kaki)
print(obj.paruparu)







class Mamalia:
    def __init__(self):
        self.paruparu = True
    
class Kucing(Mamalia):
    def __init__(self):
        super().__init__()
        self.kaki = 4


obj = Kucing()

print(obj.kaki)
print(obj.paruparu)






class Mamalia:
    kelenjarmamae = True
    def __init__(self):
        self.gigi = 'Seri/Taring/geraham'

    def bergerak(self):
        return 'Berjalan/berenang'
    
class Kucing(Mamalia):
    ekor=True
    def __init__(self):
        self.kaki = 4   

    def bersuara(self):
        return 'Meow'
    
kiwi = Kucing()
print('Suara:', kiwi.bersuara())
print('Kaki :',kiwi.kaki)
print('Ekor :',kiwi.ekor)
print('Bergerak :',kiwi.bergerak())
print('Gigi :',kiwi.kaki)
print('Kelenjar Mamae :',kiwi.ekor)

