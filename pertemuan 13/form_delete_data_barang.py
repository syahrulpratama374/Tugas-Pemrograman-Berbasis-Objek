# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'form_delete_data_barang.ui'
# Created by: PyQt5 UI code generator 5.15.9

from barang import Barang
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
            QLineEdit { 
                padding: 5px; border: 1px solid #bdc3c7; border-radius: 4px; font-size: 14px; background-color: white;
            }
            QLabel { font-size: 12px; color: #2c3e50; font-weight: bold; }
            
            /* Tombol Cari (Biru) */
            QPushButton#btn_cari { 
                background-color: #3498db; color: white; border-radius: 5px; font-weight: bold; 
            }
            QPushButton#btn_cari:hover { background-color: #2980b9; }

            /* Tombol Delete (Merah) */
            QPushButton#btn_delete { 
                background-color: #e74c3c; color: white; border-radius: 5px; font-weight: bold; 
            }
            QPushButton#btn_delete:hover { background-color: #c0392b; }

            /* Tombol Kembali (Abu-abu) */
            QPushButton#btn_kembali { 
                background-color: #95a5a6; color: white; border-radius: 5px; font-weight: bold; 
            }
            QPushButton#btn_kembali:hover { background-color: #7f8c8d; }
            
            /* Label Hasil Data (Background Putih) */
            QLabel.ResultLabel {
                background-color: white; border: 1px solid #bdc3c7; border-radius: 4px; padding: 5px; font-weight: normal;
            }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # --- Judul ---
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(0, 20, 640, 40))
        font = QtGui.QFont(); font.setFamily("Times New Roman"); font.setPointSize(16); font.setBold(True)
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setText("HAPUS DATA BARANG")

        # --- Input ID & Tombol Cari ---
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(80, 90, 100, 35))
        self.label_2.setText("Masukkan ID")
        
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(180, 90, 250, 35))
        self.lineEdit.setPlaceholderText("ID Barang...")
        
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(440, 90, 100, 35))
        self.pushButton_2.setObjectName("btn_cari")
        self.pushButton_2.setText("CARI")


        self.label_nama_title = QtWidgets.QLabel(self.centralwidget)
        self.label_nama_title.setGeometry(QtCore.QRect(80, 150, 100, 30))
        self.label_nama_title.setText("Nama Barang")
        self.label_3 = QtWidgets.QLabel(self.centralwidget) 
        self.label_3.setGeometry(QtCore.QRect(180, 150, 360, 30))
        self.label_3.setProperty("class", "ResultLabel") # Pakai style css
        self.label_3.setText("-")

        # Stok
        self.label_stok_title = QtWidgets.QLabel(self.centralwidget)
        self.label_stok_title.setGeometry(QtCore.QRect(80, 190, 100, 30))
        self.label_stok_title.setText("Stok")
        self.label_5 = QtWidgets.QLabel(self.centralwidget) 
        self.label_5.setGeometry(QtCore.QRect(180, 190, 360, 30))
        self.label_5.setProperty("class", "ResultLabel")
        self.label_5.setText("-")

        # Harga
        self.label_harga_title = QtWidgets.QLabel(self.centralwidget)
        self.label_harga_title.setGeometry(QtCore.QRect(80, 230, 100, 30))
        self.label_harga_title.setText("Harga")
        self.label_4 = QtWidgets.QLabel(self.centralwidget) # Label Output Harga
        self.label_4.setGeometry(QtCore.QRect(180, 230, 360, 30))
        self.label_4.setProperty("class", "ResultLabel")
        self.label_4.setText("-")

        # Kategori
        self.label_kategori_title = QtWidgets.QLabel(self.centralwidget)
        self.label_kategori_title.setGeometry(QtCore.QRect(80, 270, 100, 30))
        self.label_kategori_title.setText("Kategori")
        self.label_6 = QtWidgets.QLabel(self.centralwidget) # Label Output Kategori
        self.label_6.setGeometry(QtCore.QRect(180, 270, 360, 30))
        self.label_6.setProperty("class", "ResultLabel")
        self.label_6.setText("-")

        # --- Tombol Aksi ---
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(180, 340, 170, 45))
        self.pushButton.setObjectName("btn_delete")
        self.pushButton.setText("HAPUS DATA")
        
        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(370, 340, 170, 45))
        self.pushButton_3.setObjectName("btn_kembali")
        self.pushButton_3.setText("KEMBALI")

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 640, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        MainWindow.setStatusBar(self.statusbar)

        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        
        # --- KONEKSI TOMBOL ---
        self.pushButton_2.clicked.connect(self.CariData)
        self.pushButton.clicked.connect(self.DeleteData)
        self.pushButton_3.clicked.connect(self.goBack) 

    def CariData(self):
        id_barang = self.lineEdit.text()
        
        if not id_barang:
            QMessageBox.warning(None, "Peringatan", "Masukkan ID Barang terlebih dahulu!")
            return

        try:
            # Panggil method static select_data_by_id 
            data = Barang.select_data_by_id(id_barang)
            
            if data:
                # data = (id, nama, stok, harga, kategori)
                nama = data[1]
                stok = data[2]
                harga = data[3]
                kategori = data[4]
                
                self.label_3.setText(str(nama))
                self.label_5.setText(str(stok))  
                self.label_4.setText(f"Rp {str(harga)}") 
                self.label_6.setText(str(kategori))
            else:
                QMessageBox.information(None, "Info", "Data Barang tidak ditemukan!")
                self.bersihkanLabel()
                
        except Exception as e:
            QMessageBox.critical(None, "Error", f"Terjadi kesalahan: {e}")

    def DeleteData(self):
        id_barang = self.lineEdit.text()
        nama_barang = self.label_3.text()
        
        if not id_barang or nama_barang == "-":
            QMessageBox.warning(None, "Peringatan", "Cari data barang yang valid terlebih dahulu!")
            return

        # Konfirmasi Hapus 
        reply = QMessageBox.question(None, 'Konfirmasi Hapus', 
                                     f"Apakah Anda yakin ingin menghapus barang '{nama_barang}'?",
                                     QMessageBox.Yes | QMessageBox.No, QMessageBox.No)

        if reply == QMessageBox.Yes:
            try:
                Barang.delete_data(id_barang)
                QMessageBox.information(None, "Berhasil", "Data Barang berhasil dihapus!")
                self.bersihkanLabel()
                self.lineEdit.clear()
            except Exception as e:
                QMessageBox.critical(None, "Gagal", f"Gagal menghapus data: {e}")

    def bersihkanLabel(self):
        self.label_3.setText("-")
        self.label_5.setText("-")
        self.label_4.setText("-")
        self.label_6.setText("-")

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
