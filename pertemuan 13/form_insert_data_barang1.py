# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'form_insert_data_barang.ui'
# Created by: PyQt5 UI code generator 5.15.9

from barang import Barang
from kategori import Kategori
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(640, 500)
        
       
        MainWindow.setStyleSheet("""
            QLineEdit { 
                padding: 5px; 
                border: 1px solid #bdc3c7; 
                border-radius: 4px; 
                font-size: 14px;
            }
            QPushButton { 
                background-color: #3498db; 
                color: white; 
                border-radius: 5px; 
                padding: 5px; 
                font-weight: bold; 
            }
            QPushButton:hover { background-color: #2980b9; }
            /* Tombol Kembali warna Abu-abu */
            QPushButton#btn_kembali {
                background-color: #95a5a6;
            }
            QPushButton#btn_kembali:hover {
                background-color: #7f8c8d;
            }
            QComboBox { 
                padding: 5px; 
                border: 1px solid #bdc3c7; 
                border-radius: 4px; 
            }
            QLabel { font-size: 12px; color: #2c3e50; }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # --- Judul ---
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(0, 20, 640, 40))
        font = QtGui.QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(16)
        font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setText("TAMBAH DATA BARANG") 
        self.label.setObjectName("label")

        # --- Baris 1: ID ---
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(100, 100, 100, 35))
        self.label_2.setText("ID Barang")
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(220, 100, 300, 35))
        self.lineEdit.setPlaceholderText("Masukkan ID Baru...")

        # --- Baris 2: Nama ---
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(100, 150, 100, 35))
        self.label_3.setText("Nama Barang")
        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_2.setGeometry(QtCore.QRect(220, 150, 300, 35))
        self.lineEdit_2.setPlaceholderText("Masukkan Nama Barang...")

        # --- Baris 3: Stok ---
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(100, 200, 100, 35))
        self.label_4.setText("Stok")
        self.lineEdit_3 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_3.setGeometry(QtCore.QRect(220, 200, 300, 35))
        self.lineEdit_3.setPlaceholderText("Jumlah Stok...")

        # --- Baris 4: Harga ---
        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(100, 250, 100, 35))
        self.label_5.setText("Harga")
        self.lineEdit_4 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_4.setGeometry(QtCore.QRect(220, 250, 300, 35))
        self.lineEdit_4.setPlaceholderText("Harga Satuan...")

        # --- Baris 5: Kategori ---
        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setGeometry(QtCore.QRect(100, 300, 100, 35))
        self.label_6.setText("Kategori")
        self.comboBox = QtWidgets.QComboBox(self.centralwidget)
        self.comboBox.setGeometry(QtCore.QRect(220, 300, 300, 35))

        # --- Tombol Simpan ---
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(220, 370, 140, 40))
        self.pushButton.setText("SIMPAN DATA")
        self.pushButton.setObjectName("pushButton")

        # --- Tombol Kembali ---
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(380, 370, 140, 40))
        self.pushButton_2.setText("KEMBALI")
        self.pushButton_2.setObjectName("btn_kembali")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 640, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        MainWindow.setStatusBar(self.statusbar)

        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        
        # --- KONEKSI ---
        self.getDataKategori()
        self.pushButton.clicked.connect(self.InsertDataBarang) 
        self.pushButton_2.clicked.connect(self.goBack)

    def getDataKategori(self):
        try:
            data = Kategori.select_data()
            self.comboBox.addItems(data)
        except:
            pass

    def InsertDataBarang(self):
        # Ambil data dari input
        id_baru = self.lineEdit.text()
        nama_baru = self.lineEdit_2.text()
        stok_baru = self.lineEdit_3.text()
        harga_baru = self.lineEdit_4.text()
        kategori_baru = self.comboBox.currentText()
        
        # Validasi
        if not id_baru or not nama_baru or not stok_baru or not harga_baru:
            QMessageBox.warning(None, "Peringatan", "Semua data harus diisi!")
            return

        try:
            # Panggil fungsi INSERT dari class Barang
            Barang.insert_data(id_baru, nama_baru, stok_baru, harga_baru, kategori_baru)
            
            QMessageBox.information(None, "Berhasil", "Data Barang berhasil ditambahkan!")
            
            # Bersihkan form
            self.lineEdit.clear()
            self.lineEdit_2.clear()
            self.lineEdit_3.clear()
            self.lineEdit_4.clear()
            
        except Exception as e:
            QMessageBox.critical(None, "Gagal", f"Gagal menyimpan data: {e}")
    
    def goBack(self):
        from dashboard_kasir import Ui_MainWindow
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())