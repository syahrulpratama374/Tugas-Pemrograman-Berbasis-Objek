# -*- coding: utf-8 -*-

from User import User 
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QTableWidgetItem, QMessageBox, QHeaderView

import dashboard_admin as da 

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        self.MainWindow = MainWindow 
        MainWindow.setObjectName("MainWindow")
        MainWindow.setFixedSize(450, 700)
        
        # --- STYLE SHEET ---
        MainWindow.setStyleSheet("""
            QMainWindow { background-color: #1A1A2E; }
            QLabel { color: white; font-family: 'Segoe UI'; font-weight: bold; }
            QLineEdit {
                background-color: white; border-radius: 10px; padding: 8px 15px; color: black; border: 1px solid #ddd;
            }
            QTableWidget {
                background-color: white; border-radius: 10px; gridline-color: #ecf0f1; color: black;
            }
            QHeaderView::section {
                background-color: #0f206b; color: white; padding: 4px; border: none; font-weight: bold;
            }
            QPushButton {
                border-radius: 10px; font-weight: bold; color: white; padding: 10px;
            }
            QPushButton:hover { opacity: 0.9; }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # --- HEADER ---
        self.headerFrame = QtWidgets.QFrame(self.centralwidget)
        self.headerFrame.setGeometry(QtCore.QRect(0, 0, 450, 80))
        self.headerFrame.setStyleSheet("background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 #0f206b, stop:1 #22d0d6); border-bottom-left-radius: 20px; border-bottom-right-radius: 20px;")
        
        self.label_judul = QtWidgets.QLabel(self.headerFrame)
        self.label_judul.setGeometry(QtCore.QRect(0, 25, 450, 30))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        self.label_judul.setFont(font)
        self.label_judul.setAlignment(QtCore.Qt.AlignCenter)
        self.label_judul.setText("DAFTAR PENGGUNA")
        self.label_judul.setStyleSheet("background: transparent;")

        # Tombol Kembali
        self.btn_back = QtWidgets.QPushButton(self.headerFrame)
        self.btn_back.setGeometry(QtCore.QRect(15, 20, 40, 40))
        self.btn_back.setText("<")
        self.btn_back.setStyleSheet("background-color: rgba(255,255,255, 50); font-size: 20px;")
        self.btn_back.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        # --- INPUT PENCARIAN ---
        self.inputCari = QtWidgets.QLineEdit(self.centralwidget)
        self.inputCari.setGeometry(QtCore.QRect(20, 100, 410, 40))
        self.inputCari.setPlaceholderText("Cari nama atau username...")

        # --- TABEL PENGGUNA ---
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(20, 150, 410, 430))
        self.tableWidget.setColumnCount(3)
        self.tableWidget.setHorizontalHeaderLabels(["Username", "Nama Lengkap", "Status Member"]) 
        self.tableWidget.verticalHeader().setVisible(False)
        self.tableWidget.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        
        header = self.tableWidget.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents) 
        header.setSectionResizeMode(1, QHeaderView.Stretch)          
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents) 

        # --- TOMBOL AKSI (BAWAH) ---
        self.btnUpgrade = QtWidgets.QPushButton(self.centralwidget)
        self.btnUpgrade.setGeometry(QtCore.QRect(20, 600, 195, 50))
        self.btnUpgrade.setText("Jadikan Member GOLD") 
        self.btnUpgrade.setStyleSheet("background-color: #e67e22;") 
        self.btnUpgrade.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        self.btnHapus = QtWidgets.QPushButton(self.centralwidget)
        self.btnHapus.setGeometry(QtCore.QRect(235, 600, 195, 50))
        self.btnHapus.setText("Hapus User")
        self.btnHapus.setStyleSheet("background-color: #c0392b;")
        self.btnHapus.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        # KONEKSI
        self.btn_back.clicked.connect(self.goBack) 
        self.inputCari.textChanged.connect(self.cari_user)
        self.btnUpgrade.clicked.connect(self.aksi_upgrade)
        self.btnHapus.clicked.connect(self.aksi_hapus)

        self.load_data()

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Kelola Pengguna"))
    
    # --- NAVIGASI ---
    def goBack(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = da.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        self.MainWindow.close() 

    # --- LOGIKA PROGRAM ---

    def load_data(self):
        try:
            result = User.get_regular_users()

            self.tableWidget.setRowCount(0)
            
            for row, data in enumerate(result):
                self.tableWidget.insertRow(row)
                
                val_username = str(data[0])
                val_nama = str(data[1])
                val_status = str(data[2]) 
                
                # --- Item 0: Username ---
                item_username = QTableWidgetItem(val_username)
                item_username.setTextAlignment(QtCore.Qt.AlignCenter) 
                self.tableWidget.setItem(row, 0, item_username) 
                
                # --- Item 1: Nama Lengkap (RATA TENGAH) ---
                item_nama = QTableWidgetItem(val_nama)
                # Kode di bawah ini membuat teks rata tengah
                item_nama.setTextAlignment(QtCore.Qt.AlignCenter) 
                self.tableWidget.setItem(row, 1, item_nama) 
                
                # --- Item 2: Status ---
                item_status = QTableWidgetItem(val_status)
                item_status.setTextAlignment(QtCore.Qt.AlignCenter) 
                self.tableWidget.setItem(row, 2, item_status)

        except Exception as e:
            QMessageBox.critical(None, "Terjadi Kesalahan", f"Error saat memuat data:\n{e}")

    def cari_user(self):
        keyword = self.inputCari.text()
        try:
            result = User.search_regular_users(keyword)

            self.tableWidget.setRowCount(0)
            for row, data in enumerate(result):
                self.tableWidget.insertRow(row)
                
                # --- Item 0: Username ---
                self.tableWidget.setItem(row, 0, QTableWidgetItem(str(data[0])))

                # --- Item 1: Nama Lengkap (RATA TENGAH) ---
                item_nama = QTableWidgetItem(str(data[1]))
                item_nama.setTextAlignment(QtCore.Qt.AlignCenter) # Rata Tengah
                self.tableWidget.setItem(row, 1, item_nama)
                
                # --- Item 2: Status ---
                self.tableWidget.setItem(row, 2, QTableWidgetItem(str(data[2])))
            
        except Exception as e:
            print(f"Error cari: {e}")

    def aksi_upgrade(self):
        row = self.tableWidget.currentRow()
        if row < 0:
            QMessageBox.warning(None, "Peringatan", "Pilih user di tabel terlebih dahulu!")
            return
        
        username = self.tableWidget.item(row, 0).text()
        status_skrg = self.tableWidget.item(row, 2).text()
        
        if status_skrg == 'Gold':
            QMessageBox.information(None, "Info", "User ini sudah Gold!")
            return
        
        new_status = 'Gold' 
        
        tanya = QMessageBox.question(None, "Konfirmasi Upgrade", 
                                     f"Yakin upgrade '{username}' dari {status_skrg} menjadi {new_status}?", 
                                     QMessageBox.Yes | QMessageBox.No)
        
        if tanya == QMessageBox.Yes:
            try:
                User.upgrade_member_status(username, new_status)
                
                QMessageBox.information(None, "Berhasil", f"User berhasil di-upgrade ke {new_status}!")
                self.load_data() 
            except Exception as e:
                QMessageBox.critical(None, "Error", f"Gagal update status: {e}")

    def aksi_hapus(self):
        row = self.tableWidget.currentRow()
        if row < 0:
            QMessageBox.warning(None, "Peringatan", "Pilih user yang ingin dihapus!")
            return
        
        username = self.tableWidget.item(row, 0).text()
        
        tanya = QMessageBox.warning(None, "Hapus User", f"PERINGATAN: Menghapus '{username}' akan menghapus semua riwayat pesanannya juga.\nLanjutkan?", QMessageBox.Yes | QMessageBox.No)
        if tanya == QMessageBox.Yes:
            try:
                if User.delete_user_full(username):
                    QMessageBox.information(None, "Berhasil", "User telah dihapus.")
                    self.load_data()
                else:
                     QMessageBox.critical(None, "Error", "Gagal menghapus user. Cek konsol untuk detail error.")
            except Exception as e:
                QMessageBox.critical(None, "Error", f"Gagal hapus: {e}")

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())