# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox

import kelola_pengguna as kpg
import kelola_pesanan as kp
import laporan_keuangan as lk
import log as fl 
import form_tambah_member as ftm 

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        
        self.MainWindow = MainWindow 
        
        MainWindow.setObjectName("MainWindow")
        MainWindow.setFixedSize(430, 680)
        
        # --- STYLE SHEET ---
        # PERUBAHAN: Saya menghapus bagian "QPushButton#btnLogout { ... }"
        # Sekarang tombol logout akan mengikuti gaya QPushButton umum di atasnya.
        MainWindow.setStyleSheet("""
            QMainWindow { background-color: #1A1A2E; }
            QLabel { color: white; font-family: 'Segoe UI', sans-serif; }
            
            /* Gaya Umum untuk SEMUA Tombol */
            QPushButton {
                background-color: white; 
                color: #1A1A2E; 
                border-radius: 15px;
                font-size: 16px; 
                font-weight: bold; 
                text-align: left;
                padding-left: 20px; 
                border: 1px solid #ddd;
            }
            QPushButton:hover { 
                background-color: #22d0d6; 
                color: #0f1b57; 
                border: none; 
            }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # --- HEADER ---
        self.headerFrame = QtWidgets.QFrame(self.centralwidget)
        self.headerFrame.setGeometry(QtCore.QRect(15, 15, 400, 140))
        self.headerFrame.setStyleSheet("""
            background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 #0f206b, stop:1 #22d0d6);
            border-radius: 20px;
        """)
        
        self.labelWelcome = QtWidgets.QLabel(self.headerFrame)
        self.labelWelcome.setGeometry(QtCore.QRect(20, 30, 360, 30))
        self.labelWelcome.setText("Administrator Area")
        self.labelWelcome.setStyleSheet("background: transparent; font-size: 12pt;")

        self.labelAdminName = QtWidgets.QLabel(self.headerFrame)
        self.labelAdminName.setGeometry(QtCore.QRect(20, 60, 360, 50))
        self.labelAdminName.setText("Selamat Datang!")
        self.labelAdminName.setStyleSheet("background: transparent; font-size: 24pt; font-weight: bold;")

        # --- TOMBOL MENU ---
        
        # 1. KELOLA PENGGUNA
        self.btnAnggota = QtWidgets.QPushButton(self.centralwidget)
        self.btnAnggota.setGeometry(QtCore.QRect(15, 190, 400, 70))
        self.btnAnggota.setText(" Kelola Pengguna")
        self.btnAnggota.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        
        # 2. TAMBAH MEMBER BARU
        self.btnTambahMember = QtWidgets.QPushButton(self.centralwidget)
        self.btnTambahMember.setGeometry(QtCore.QRect(15, 280, 400, 70)) 
        self.btnTambahMember.setText(" Tambah Member Baru")
        self.btnTambahMember.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        # 3. KELOLA PESANAN
        self.btnPesanan = QtWidgets.QPushButton(self.centralwidget)
        self.btnPesanan.setGeometry(QtCore.QRect(15, 370, 400, 70)) 
        self.btnPesanan.setText(" Kelola Pesanan & Validasi")
        self.btnPesanan.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        # 4. LAPORAN KEUANGAN
        self.btnLaporan = QtWidgets.QPushButton(self.centralwidget)
        self.btnLaporan.setGeometry(QtCore.QRect(15, 460, 400, 70)) 
        self.btnLaporan.setText(" Laporan Keuangan")
        self.btnLaporan.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        # 5. LOGOUT (Sekarang gayanya sama dengan tombol lain)
        self.btnLogout = QtWidgets.QPushButton(self.centralwidget)
        self.btnLogout.setGeometry(QtCore.QRect(15, 580, 400, 70)) # Ukuran tinggi saya samakan jadi 70 agar seragam
        self.btnLogout.setObjectName("btnLogout")
        self.btnLogout.setText(" Logout Admin")
        self.btnLogout.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        MainWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        
        # --- KONEKSI FUNGSI ---
        self.btnAnggota.clicked.connect(self.bukaKelolaPengguna)
        self.btnTambahMember.clicked.connect(self.bukaTambahMember) 
        self.btnPesanan.clicked.connect(self.bukaKelolaPesanan)
        self.btnLaporan.clicked.connect(self.bukaLaporan)
        self.btnLogout.clicked.connect(self.aksiLogout)

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle("Dashboard Admin")

    def bukaTambahMember(self):
        """Membuka jendela Tambah Member dan menutup Dashboard Admin."""
        self.window = QtWidgets.QWidget() 
        self.ui = ftm.Ui_TambahMemberForm()
        self.ui.setupUi(self.window)
        self.window.show()
        self.MainWindow.close() 

    def bukaKelolaPengguna(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = kpg.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        self.MainWindow.close() 

    def bukaKelolaPesanan(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = kp.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        self.MainWindow.close()

    def bukaLaporan(self):
        self.window = QtWidgets.QMainWindow()
        self.ui = lk.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        self.MainWindow.close()

    def aksiLogout(self):
        reply = QMessageBox.question(None, 'Logout', 'Yakin ingin keluar?', QMessageBox.Yes | QMessageBox.No)
        if reply == QMessageBox.Yes:
            # Navigasi ke login
            self.window_login = QtWidgets.QWidget() 
            self.ui_login = fl.Ui_AdminLoginForm() 
            self.ui_login.setupUi(self.window_login)
            self.window_login.show()
            
            # Tutup dashboard admin
            self.MainWindow.close()

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow() 
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())