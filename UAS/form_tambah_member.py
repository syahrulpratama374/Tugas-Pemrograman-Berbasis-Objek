# -*- coding: utf-8 -*-

from koneksi import get_koneksi
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import QMessageBox, QWidget

import dashboard_admin as da 

class Ui_TambahMemberForm(object):
    def setupUi(self, Form):
        # Menyimpan referensi Form agar bisa ditutup di goBack
        self.Form = Form 

        Form.setObjectName("Form")
        Form.setFixedSize(350, 480) # Ukuran sedikit lebih besar
        
        # --- STYLE SHEET (Mengikuti Gaya Aplikasi) ---
        Form.setStyleSheet("""
            QWidget { background-color: #1A1A2E; }
            QLabel { color: white; font-family: 'Segoe UI'; font-weight: bold; font-size: 14px; }
            QLineEdit {
                background-color: white;
                border: 1px solid #0f206b;
                border-radius: 8px;
                padding: 8px;
                color: black;
                font-size: 14px;
            }
            QPushButton {
                border-radius: 8px;
                font-weight: bold;
                color: white;
                padding: 10px;
                font-size: 15px;
            }
        """)

        self.centralwidget = QtWidgets.QWidget(Form)
        
        # --- HEADER ---
        self.headerFrame = QtWidgets.QFrame(Form)
        self.headerFrame.setGeometry(QtCore.QRect(0, 0, 350, 70))
        self.headerFrame.setStyleSheet("background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 #0f206b, stop:1 #22d0d6); border-bottom-left-radius: 15px; border-bottom-right-radius: 15px;")
        
        self.label_judul = QtWidgets.QLabel(self.headerFrame)
        self.label_judul.setGeometry(QtCore.QRect(0, 20, 350, 30))
        font = QtGui.QFont()
        font.setPointSize(16)
        font.setBold(True)
        self.label_judul.setFont(font)
        self.label_judul.setAlignment(QtCore.Qt.AlignCenter)
        self.label_judul.setText("TAMBAH MEMBER BARU")
        self.label_judul.setStyleSheet("background: transparent;")

        # Tombol Kembali
        self.btn_back = QtWidgets.QPushButton(self.headerFrame)
        self.btn_back.setGeometry(QtCore.QRect(10, 15, 40, 40))
        self.btn_back.setText("<")
        self.btn_back.setStyleSheet("background-color: rgba(255,255,255, 50); font-size: 20px;")
        self.btn_back.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        # --- INPUT FORM ---
        
        y_start = 100
        
        # Nama Lengkap
        self.labelNama = QtWidgets.QLabel(Form)
        self.labelNama.setGeometry(QtCore.QRect(30, y_start, 290, 20))
        self.labelNama.setText("Nama Lengkap")
        self.inputNama = QtWidgets.QLineEdit(Form)
        self.inputNama.setGeometry(QtCore.QRect(30, y_start + 25, 290, 40))

        # Username
        y_start += 70
        self.labelUser = QtWidgets.QLabel(Form)
        self.labelUser.setGeometry(QtCore.QRect(30, y_start, 290, 20))
        self.labelUser.setText("Username")
        self.inputUser = QtWidgets.QLineEdit(Form)
        self.inputUser.setGeometry(QtCore.QRect(30, y_start + 25, 290, 40))
        
        # Password
        y_start += 70
        self.labelPass = QtWidgets.QLabel(Form)
        self.labelPass.setGeometry(QtCore.QRect(30, y_start, 290, 20))
        self.labelPass.setText("Password")
        self.inputPass = QtWidgets.QLineEdit(Form)
        self.inputPass.setGeometry(QtCore.QRect(30, y_start + 25, 290, 40))
        self.inputPass.setEchoMode(QtWidgets.QLineEdit.Password) 
        
        # Catatan Status Member (Non-Editable)
        y_start += 70
        self.labelStatus = QtWidgets.QLabel(Form)
        self.labelStatus.setGeometry(QtCore.QRect(30, y_start, 290, 20))
        self.labelStatus.setText("Status Loyalitas Awal")
        self.labelStatusTampil = QtWidgets.QLabel(Form)
        self.labelStatusTampil.setGeometry(QtCore.QRect(30, y_start + 25, 290, 40))
        self.labelStatusTampil.setText("SILVER")
        self.labelStatusTampil.setStyleSheet("background-color: qlineargradient; font-size: 16px; border: 1px solid #2ecc71; border-radius: 5px; padding: 5px;")


        # Tombol Simpan
        y_start += 80
        self.btnSimpan = QtWidgets.QPushButton(Form)
        self.btnSimpan.setGeometry(QtCore.QRect(30, y_start, 290, 45))
        self.btnSimpan.setText("Simpan Member Baru")
        self.btnSimpan.setStyleSheet("background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:1, y2:1, stop:0 #0f206b, stop:1 #22d0d6); border-bottom-left-radius: 15px; border-bottom-right-radius: 15px;")
        self.btnSimpan.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))

        self.retranslateUi(Form)
        QtCore.QMetaObject.connectSlotsByName(Form)
        
        # --- KONEKSI LOGIKA ---
        self.btn_back.clicked.connect(self.goBack)
        self.btnSimpan.clicked.connect(self.aksiSimpanMember)


    def retranslateUi(self, Form):
        _translate = QtCore.QCoreApplication.translate
        Form.setWindowTitle(_translate("Form", "Tambah Member"))

    def goBack(self):
        """Kembali ke Dashboard Admin."""
        # Menggunakan QMainWindow karena dashboard_admin.py menggunakannya
        self.window = QtWidgets.QMainWindow()
        self.ui = da.Ui_MainWindow()
        self.ui.setupUi(self.window)
        self.window.show()
        self.Form.close() 

    def aksiSimpanMember(self):
        """Menyimpan data member baru ke tabel USERS, dengan ROLE='User' dan STATUS_MEMBER='Silver'."""
        username = self.inputUser.text().strip()
        password = self.inputPass.text()
        nama_lengkap = self.inputNama.text().strip()
        
        role = 'User' # Peran sistem
        status_member = 'Silver' # Status loyalitas awal

        if not username or not password or not nama_lengkap:
            QMessageBox.warning(None, "Peringatan", "Semua kolom harus diisi!")
            return

        conn = get_koneksi()
        if conn is None: return
        cursor = conn.cursor()
        
        try:
            # 1. Cek Duplikasi Username
            cursor.execute("SELECT USERNAME FROM USERS WHERE USERNAME = %s", (username,))
            if cursor.fetchone():
                QMessageBox.critical(None, "Gagal", "Username sudah digunakan. Mohon gunakan username lain.")
                return

            # 2. Insert Data Baru
            # Memasukkan data ke kolom USERNAME, PASSWORD, NAMA_LENGKAP, ROLE, dan STATUS_MEMBER
            sql = "INSERT INTO USERS (USERNAME, PASSWORD, NAMA_LENGKAP, ROLE, STATUS_MEMBER) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(sql, (username, password, nama_lengkap, role, status_member))
            conn.commit()
            
            QMessageBox.information(None, "Sukses", f"Member '{username}' berhasil ditambahkan! Status: {status_member}")
            
            # Bersihkan Form
            self.inputUser.clear()
            self.inputPass.clear()
            self.inputNama.clear()

        except Exception as e:
            QMessageBox.critical(None, "Error Database", f"Gagal menyimpan data: {e}")

        finally:
            cursor.close()
            conn.close()


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Form = QtWidgets.QWidget()
    ui = Ui_TambahMemberForm()
    ui.setupUi(Form)
    Form.show()
    sys.exit(app.exec_())