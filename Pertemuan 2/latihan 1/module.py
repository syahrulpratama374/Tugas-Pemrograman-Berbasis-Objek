print('ini adalah teks dari modul')
print(__name__)

if __name__ == "__main__":
      print("yang anda jalankan adalah file module.py ")
else:
      print("Anda mengimport module.py")

counter = 0   
__counter1 = 0

def jumlahkan(list):
      global __counter1
      __counter1 += 1
      hasiljml = 0
      for element in list:
            hasiljml += element
      return hasiljml


def kalikan(list):
      global __counter1
      __counter1 += 1
      hasilkali = 1
      for element in list:
            hasilkali *= element
      return hasilkali
