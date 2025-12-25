# -*- coding: utf-8 -*-

from PyQt5 import QtCore, QtGui, QtWidgets
from User import User
from PyQt5.QtWidgets import QMessageBox

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(500, 600)
        
        MainWindow.setStyleSheet("""
            QMainWindow { background-color: #f0f2f5; }
            QLabel { color: #2d3436; font-size: 14px; }
            QLineEdit { 
                padding: 10px; border: 1px solid #dfe6e9; border-radius: 5px; background: white;
            }
            QComboBox { 
                padding: 10px; border: 1px solid #dfe6e9; border-radius: 5px; background: white;
            }
            QPushButton {
                background-color: #0984e3; color: white; border-radius: 8px; font-weight: bold; padding: 10px;
            }
            QPushButton:hover { background-color: #74b9ff; }
            QPushButton#btn_batal { background-color: #d63031; }
            QPushButton#btn_batal:hover { background-color: #ff7675; }
        """)

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")

        # --- JUDUL ---
        self.label_judul = QtWidgets.QLabel(self.centralwidget)
        self.label_judul.setGeometry(QtCore.QRect(0, 30, 500, 40))
        font = QtGui.QFont(); font.setPointSize(18); font.setBold(True)
        self.label_judul.setFont(font)
        self.label_judul.setAlignment(QtCore.Qt.AlignCenter)
        self.label_judul.setText("REGISTRASI AKUN")

        # --- FORM INPUT ---
        # Nama Lengkap
        self.label_nama = QtWidgets.QLabel(self.centralwidget)
        self.label_nama.setGeometry(QtCore.QRect(50, 90, 400, 20))
        self.label_nama.setText("Nama Lengkap")
        self.input_nama = QtWidgets.QLineEdit(self.centralwidget)
        self.input_nama.setGeometry(QtCore.QRect(50, 115, 400, 40))
        self.input_nama.setPlaceholderText("Masukkan nama lengkap Anda")

        # Username
        self.label_user = QtWidgets.QLabel(self.centralwidget)
        self.label_user.setGeometry(QtCore.QRect(50, 170, 400, 20))
        self.label_user.setText("Username")
        self.input_user = QtWidgets.QLineEdit(self.centralwidget)
        self.input_user.setGeometry(QtCore.QRect(50, 195, 400, 40))
        self.input_user.setPlaceholderText("Buat username unik")

        # Password
        self.label_pass = QtWidgets.QLabel(self.centralwidget)
        self.label_pass.setGeometry(QtCore.QRect(50, 250, 400, 20))
        self.label_pass.setText("Password")
        self.input_pass = QtWidgets.QLineEdit(self.centralwidget)
        self.input_pass.setGeometry(QtCore.QRect(50, 275, 400, 40))
        self.input_pass.setEchoMode(QtWidgets.QLineEdit.Password)
        self.input_pass.setPlaceholderText("Masukkan password")

        # Level (Opsi: Admin / Kasir)
        self.label_level = QtWidgets.QLabel(self.centralwidget)
        self.label_level.setGeometry(QtCore.QRect(50, 330, 400, 20))
        self.label_level.setText("Daftar Sebagai")
        self.combo_level = QtWidgets.QComboBox(self.centralwidget)
        self.combo_level.setGeometry(QtCore.QRect(50, 355, 400, 40))
        self.combo_level.addItems(["Kasir", "Admin"]) # Default Kasir agar aman

        # --- TOMBOL ---
        self.btn_daftar = QtWidgets.QPushButton(self.centralwidget)
        self.btn_daftar.setGeometry(QtCore.QRect(50, 430, 400, 45))
        self.btn_daftar.setText("DAFTAR SEKARANG")

        self.btn_batal = QtWidgets.QPushButton(self.centralwidget)
        self.btn_batal.setObjectName("btn_batal")
        self.btn_batal.setGeometry(QtCore.QRect(50, 490, 400, 45))
        self.btn_batal.setText("KEMBALI KE LOGIN")

        MainWindow.setCentralWidget(self.centralwidget)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

   
        self.btn_daftar.clicked.connect(self.aksi_daftar)
        self.btn_batal.clicked.connect(self.kembali_login)

    def aksi_daftar(self):
        nama = self.input_nama.text()
        username = self.input_user.text()
        password = self.input_pass.text()
        level = self.combo_level.currentText()

        # 1. Validasi Input Kosong
        if nama == "" or username == "" or password == "":
            QMessageBox.warning(None, "Peringatan", "Semua data harus diisi!")
            return

        # 2. Cek Username Duplikat
        if User.cek_username(username):
            QMessageBox.warning(None, "Gagal", "Username sudah digunakan, ganti yang lain!")
            return

        # 3. Proses Simpan
        try:
            # Membuat objek user baru dan menyimpannya
            user_baru = User(username, nama, password, level)
            user_baru.insert_data()
            
            QMessageBox.information(None, "Berhasil", "Registrasi Berhasil! Silakan Login.")
            self.kembali_login() # Otomatis pindah ke login setelah sukses
        except Exception as e:
            QMessageBox.critical(None, "Error", f"Terjadi kesalahan: {e}")

    def kembali_login(self):
        import form_login as fl 
        self.window = QtWidgets.QMainWindow()
        self.ui = fl.Ui_MainWindow()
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