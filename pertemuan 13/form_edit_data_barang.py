# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'form_edit_data_barang.ui'
# Created by: PyQt5 UI code generator 5.15.9

from barang import Barang
from kategori import Kategori
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox 

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        
    
        MainWindow.setFixedSize(640, 500)
        MainWindow.setWindowIcon(QtGui.QIcon()) 
        MainWindow.setWindowFlags(
            QtCore.Qt.Window | 
            QtCore.Qt.WindowMinimizeButtonHint | 
            QtCore.Qt.WindowCloseButtonHint | 
            QtCore.Qt.MSWindowsFixedSizeDialogHint
        )


        MainWindow.setStyleSheet("""
            QMainWindow { background-color: #ecf0f1; }
            QLabel { font-size: 12px; color: #2c3e50; font-weight: bold; }
            QLineEdit { 
                padding: 6px; border: 1px solid #bdc3c7; border-radius: 4px; font-size: 14px; background: white;
            }
            QComboBox { 
                padding: 5px; border: 1px solid #bdc3c7; border-radius: 4px; background: white;
            }
            /* Tombol Biru */
            QPushButton { 
                background-color: #3498db; color: white; border-radius: 5px; padding: 6px; font-weight: bold; 
            }
            QPushButton:hover { background-color: #2980b9; }
            
            /* Tombol Kembali (Abu-abu) */
            QPushButton#btn_back { background-color: #95a5a6; }
            QPushButton#btn_back:hover { background-color: #7f8c8d; }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # --- JUDUL ---
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(0, 20, 640, 40))
        font = QtGui.QFont(); font.setFamily("Times New Roman"); font.setPointSize(16); font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setText("EDIT DATA BARANG")

        # --- BARIS 1: ID & CARI ---
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(80, 90, 100, 30))
        self.label_2.setText("ID Barang")
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(180, 90, 230, 35))
        self.lineEdit.setPlaceholderText("Masukkan ID...")
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(420, 90, 100, 35))
        self.pushButton_2.setText("CARI")

        # --- BARIS 2: NAMA ---
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(80, 140, 100, 30))
        self.label_3.setText("Nama Barang")
        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_2.setGeometry(QtCore.QRect(180, 140, 340, 35))

        # --- BARIS 3: STOK ---
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(80, 190, 100, 30))
        self.label_4.setText("Stok")
        self.lineEdit_3 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_3.setGeometry(QtCore.QRect(180, 190, 340, 35))

        # --- BARIS 4: HARGA ---
        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(80, 240, 100, 30))
        self.label_5.setText("Harga")
        self.lineEdit_4 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_4.setGeometry(QtCore.QRect(180, 240, 340, 35))

        # --- BARIS 5: KATEGORI ---
        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setGeometry(QtCore.QRect(80, 290, 100, 30))
        self.label_6.setText("Kategori")
        self.comboBox = QtWidgets.QComboBox(self.centralwidget)
        self.comboBox.setGeometry(QtCore.QRect(180, 290, 340, 35))

        # --- TOMBOL UPDATE ---
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(180, 360, 160, 45))
        self.pushButton.setText("UPDATE DATA")

        # --- TOMBOL KEMBALI ---
        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(360, 360, 160, 45))
        self.pushButton_3.setObjectName("btn_back")
        self.pushButton_3.setText("KEMBALI")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 640, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        
        # --- KONEKSI ---
        self.getDataKategori()
        self.pushButton_2.clicked.connect(self.CariData)
        self.pushButton.clicked.connect(self.UpdateData)
        self.pushButton_3.clicked.connect(self.goBack)

    def getDataKategori(self):
        try:
            data = Kategori.select_data()
            self.comboBox.addItems(data)
        except Exception as e:
            print(f"Error loading kategori: {e}")

    def CariData(self):
        id_barang = self.lineEdit.text()
        
        if not id_barang:
            QMessageBox.warning(None, "Peringatan", "Masukkan ID Barang terlebih dahulu!")
            return

        try:
            data = Barang.select_data_by_id(id_barang)
            
            if data:
                # data = (id, nama, stok, harga, kategori)
                nama = data[1]
                stok = data[2]
                harga = data[3]
                kategori = data[4]
                
                self.lineEdit_2.setText(str(nama))
                self.lineEdit_3.setText(str(stok))
                self.lineEdit_4.setText(str(harga))
                self.comboBox.setCurrentText(str(kategori))
            else:
                QMessageBox.information(None, "Info", "Data Barang tidak ditemukan!")
                self.lineEdit_2.clear()
                self.lineEdit_3.clear()
                self.lineEdit_4.clear()
        except Exception as e:
            QMessageBox.critical(None, "Error", f"Terjadi kesalahan: {e}")

    def UpdateData(self):
        id_baru = self.lineEdit.text()
        nama_baru = self.lineEdit_2.text()
        stok_baru = self.lineEdit_3.text()
        harga_baru = self.lineEdit_4.text()
        kategori_baru = self.comboBox.currentText()
        
        # Validasi
        if not id_baru or not nama_baru:
             QMessageBox.warning(None, "Peringatan", "Pastikan data sudah dicari dan diisi!")
             return

        try:
 
            Barang.update_data(nama_baru, stok_baru, harga_baru, kategori_baru, id_baru)
            
            QMessageBox.information(None, "Berhasil", "Data Barang berhasil diupdate!")
            
            # Bersihkan form
            self.lineEdit.clear()
            self.lineEdit_2.clear()
            self.lineEdit_3.clear()
            self.lineEdit_4.clear()
            
        except Exception as e:
            QMessageBox.critical(None, "Gagal", f"Gagal mengupdate data: {e}")

    def goBack(self):
        
        from dashboard_kasir import Ui_MainWindow
        self.window = QtWidgets.QMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        QtWidgets.QApplication.instance().activeWindow().close()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Edit Data Barang"))

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())